from pathlib import Path
import numpy as np,pandas as pd,json,base64,hashlib,zipfile
from scipy.spatial import cKDTree
from astropy.coordinates import SkyCoord
from astropy.time import Time
from astropy.cosmology import Planck18 as cos
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import warnings,cv2,asdf
warnings.filterwarnings('ignore');cv2.setNumThreads(2)
from extend import decode
U=Path('union');R=Path('records')
def save(name,a):a.to_csv(R/(name+'.csv'),index=False)
def pack(name,x):Path('assets/'+name).write_text(json.dumps(x,separators=(',',':'),allow_nan=False))
def compact(a,n=6):return json.loads(a.to_json(orient='split',index=False,double_precision=n))
def jpg(x):return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',x,[cv2.IMWRITE_JPEG_QUALITY,90])[1]).decode()
manifest=pd.read_csv(R/'manifest.csv')
def cat(i):
 with zipfile.ZipFile('../Sky-data.zip') as z:
  q=pd.DataFrame(decode(z,manifest.loc[i]));q['obs']=i;return q
def xy(a,ra,dec):return np.c_[(a.ra.values-ra)*np.cos(np.radians(dec)),a.dec.values-dec]*3600
def cross(X,Y,tol):
 # target X and reference Y, both in one tangent-plane approximation
 T=cKDTree(Y);A=cKDTree(X)
 ds,js=T.query(X,k=2);rev=A.query(Y)[1];j=js[:,0];d=ds[:,0]
 valid=(rev[j]==np.arange(len(X)))&(d<tol)&(ds[:,1]>2*tol)
 return j,d,valid
def controls(X,Y,tol):
 return np.array([cross(X+[r*np.cos(a),r*np.sin(a)],Y,tol)[2].sum() for r in [2,5,9] for a in np.arange(8)*np.pi/4])
def roman(field,band,tile='',allrows=False):
 s=manifest[(manifest.field==field)&(manifest.band==band)&manifest.name.str.contains(tile)]
 q=cat(s.n.idxmax());q=q[(q.image_flags==0)&(q.warning_flags==0)&np.isfinite(q.ra+q.dec)]
 if not allrows:q=q[(q.psf_flags==0)&(q.psf_flux>5*q.psf_flux_err)&(q.psf_flux_err>0)]
 return q.reset_index(drop=True)
def gaia(field,epoch):
 q=pd.read_csv(U/(field+'.csv'),dtype={'source_id':str}).dropna(subset=['pmra','pmdec'])
 q['ra0']=q.ra;q['dec0']=q.dec
 q['ra']+=(epoch-2016)*q.pmra/3.6e6/np.cos(np.radians(q.dec));q['dec']+=(epoch-2016)*q.pmdec/3.6e6
 q['good']=(q.ruwe<1.4)&(q.parallax_error>0)&(q.parallax/q.parallax_error>=10)
 q['pc']=np.where(q.good,1000/q.parallax,np.nan)
 q['vsky']=.00474047*q.pc*np.hypot(q.pmra,q.pmdec)
 return q.reset_index(drop=True)
def sample(src,x,y):
 return map_coordinates(src,[y,x],order=1,cval=np.nan)
# WCS inversion on a sampled grid, interpolated for plate display only
def atlas():
 small=[]
 for field,ra,dec,size,h,span,pats in [('Carina',159.213,-58.624,1720,874,430,['f770w','f1130w','f1280w','f1800w','f213','f062']),('Orion',83.81342,-5.37308,1344,1344,272,['f213']),('COSMOS',150.09344,2.20572,1480,1480,273,['f158'])]:
  print(field,flush=True);step=span/size;tx,ty=np.meshgrid(np.linspace(.5-size/2,size/2-.5,90),np.linspace(h/2-.5,.5-h/2,64))
  a=ra-tx*step/np.cos(np.radians(dec))/3600;d=dec+ty*step/3600
  from scipy.interpolate import RectBivariateSpline
  def interp(v):return RectBivariateSpline(np.linspace(0,h-1,64),np.linspace(0,size-1,90),v)(np.arange(h),np.arange(size))
  planes={}
  for band in pats:
   if band in ['f770w','f1130w','f1280w','f1800w']:
    paths=[U/'independent.fits' if band=='f1130w' else U/(band+'.fits')]
   else:
    folder=Path('../photometry/data') if field=='Carina' else U;paths=sorted(folder.glob('*'+band+'*coadd.asdf'))
   img=np.full((h,size),np.nan)
   for p in paths:
    if p.suffix=='.fits':
     with fits.open(p) as f:
      assert f[0].header['FILTER'].lower()==band and f[1].header['BUNIT']=='MJy/sr';sw=WCS(f[1].header);x,y=sw.world_to_pixel_values(a,d);data=f[1].data.astype('f');data[f['WHT'].data<=0]=np.nan
    else:
     with asdf.open(p) as f:
      meta=f['roman'];sw=meta['meta']['wcs'];x,y=sw.invert(a,d,with_bounding_box=False)
      data=np.asarray(meta['data']).copy();data[np.asarray(meta['weight'])<=0]=np.nan
    xx,yy=interp(x),interp(y);ratio=abs(np.nanmedian(np.diff(xx,axis=1)));print(band,p.name,round(ratio,3),flush=True)
    if ratio>1.5:data=cv2.GaussianBlur(data,(0,0),ratio*.4)
    im=sample(data,xx,yy);ok=np.isfinite(im);img[ok]=im[ok]
    small.append(dict(field=field,band=band,source=p.name,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),ra=ra,dec=dec,step=step,width=size,height=h,url=(Path(str(p)+'.url').read_text() if p.parent==U else 'https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='+p.name)))
    del data,im,xx,yy
   print(band,float(np.mean(np.isfinite(img))),flush=True);planes[band]=img
  def stretch(z,q=99.8,k=26):
   lo,hi=np.nanpercentile(z,[.6,q]);return np.clip(np.arcsinh(np.clip((z-lo)/(hi-lo),0,1)*k)/np.arcsinh(k),0,1)
  def rgb(k,b,g,r):
   out=np.stack([b,g,r],axis=2);out=np.uint8(np.nan_to_num(out)*255);cv2.imwrite('union/'+k+'.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,91]);pack(k,jpg(out))
  if field=='COSMOS':
   r=stretch(planes['f158'],99.95,15);rgb('plateCosmos',np.sqrt(r)*.76+r*.24,r,r**1.09)
  else:
   r=stretch(planes['f213'],99.4,20)
   if field=='Orion':rgb('plateOrion',r**.91,r,r**.88);continue
   v=stretch(planes['f062'],99.45,10)
   rgb('plate'+field,v,.42*r+.58*v,r)
   if field=='Carina':
    s,t,l,m=[stretch(planes[k],99.94,12) for k in pats[:4]];rgb('plateDust',s,.52*t+.48*l,m)
    np.savez(U/'grid.npz',**planes)
 save('sky_images',pd.DataFrame(small))
if __name__=='__main__':atlas()
