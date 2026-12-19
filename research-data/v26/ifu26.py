"""Fixed ICRS and nod-control extractions from MAST SCI, ERR, DQ, WMAP. Python 3.12."""
import numpy as np,json,glob,warnings,sys
from pathlib import Path
from get26 import digest,base
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord
from astropy.cosmology import Planck18
from astropy import units as u
from scipy.ndimage import label
from PIL import Image
from orbit26 import fetch as orbit
warnings.filterwarnings('ignore',category=RuntimeWarning)
root=Path('out');pics=root/'figures';pics.mkdir(exist_ok=True,parents=True)
products=[];spectra={};records={};maps={}
def mad(x):return 1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
def load(p):
 h=fits.open(p);a=h[1];c=a.header;m=h[0].header
 assert c['BUNIT']=='MJy/sr' and c['CRPIX3']==1
 v=a.data.copy();e=h['ERR'].data
 mask=(h['DQ'].data==0)&(h['WMAP'].data>0)&np.isfinite(e)&(e>0)
 v[~mask]=np.nan
 w=c['CRVAL3']+np.arange(len(v))*c['CDELT3']
 step=c['CDELT1']*3600
 X,Y=c['CRPIX1']-1,c['CRPIX2']-1
 x=X-(m['TARG_RA']-c['CRVAL1'])*3600*np.cos(np.deg2rad(c['CRVAL2']))/step
 y=Y+(m['TARG_DEC']-c['CRVAL2'])*3600/step
 assert c['PC1_1']==-1 and c['PC2_2']==1
 products.append(dict(id=p.name,url=base+p.name,sha256=digest(p),bytes=p.stat().st_size,program=int(m['PROGRAM']),filter=m.get('GRATING') or 'CH2-SHORT',start=m['DATE-BEG'],end=m['DATE-END'],created=m['DATE'],exp=m['EFFEXPTM'],pipeline=m['CAL_VER'],context=m['CRDS_CTX'],unit=c['BUNIT'],ra=c['CRVAL1'],dec=c['CRVAL2'],bk=m.get('S_BKDSUB'),master=m.get('S_MSBSUB'),sr=c['PIXAR_SR']))
 return v,w,step,c['PIXAR_SR']*1e12,x,y
def ap(v,x,y,r,step,scale):
 iy,ix=np.indices(v.shape[1:]);d=step*np.hypot(ix-x,iy-y)
 core=d<=r;ann=(d>1.65*r)&(d<=2.5*r)
 u=v[:,core];z=v[:,ann];count=np.isfinite(u).sum(1)
 local=np.nanmedian(z,axis=1)
 f=(np.nanmean(u,axis=1)-local)*core.sum()*scale
 f[(count<.85*core.sum())|(np.isfinite(z).sum(1)<.60*ann.sum())]=np.nan
 return f
def band(w,f,center,width):
 q=abs(w-center)
 side=(q>1.25*width)&(q<=2.35*width)&np.isfinite(f)
 signal=(q<=width)
 ok=signal&np.isfinite(f)
 if ok.sum()<.85*signal.sum() or min((side&(w>center)).sum(),(side&(w<center)).sum())<.65*width/np.diff(w)[0]:return np.nan
 # Side medians define a sloping continuum. Integrate Fnu dnu.
 dx=w-center
 ends=[side&(dx<0),side&(dx>0)]
 cont=np.interp(w[ok],[np.median(w[s]) for s in ends],[np.median(f[s]) for s in ends])
 return float(np.sum((f[ok]-cont)*2.99792458e14*np.diff(w)[0]/w[ok]**2)*1e-12*signal.sum()/ok.sum())
def fig(k,v,x,y,r,step):
 h=13 if step<.12 else 10
 ix,iy=round(x),round(y);u=v[iy-h:iy+h+1,ix-h:ix+h+1][::-1];ok=np.isfinite(u)
 m=np.nanmedian(u);s=mad(u)
 t=np.clip(.24+.21*np.arcsinh((u-m)/(1.6*s)),0,1);t[~ok]=0
 rgb=np.uint8(np.stack([t**1.6,t**.87,t**.66],axis=-1)*255)
 Image.fromarray(rgb).resize((364,364),0).save(pics/(k+'.png'),optimize=True)
 maps[k]=dict(x=(x-ix+h+.5)/(2*h+1),y=(iy-y+h+.5)/(2*h+1),scale=step,side=step*(2*h+1),radius=r,median=float(m),noise=float(s))
def sample(k,v,w,step,scale,x,y,rads,windows,bandlim):
 f=[]
 for rad in rads:
  flux=ap(v,x,y,rad,step,scale)
  spectra[k+['.small','','.large'][rads.index(rad)]]=np.column_stack([w,flux])
  if rad==rads[1]:
   fig(k,np.nanmedian(v[(w>bandlim[0])&(w<bandlim[1])],axis=0),x,y,rad,step)
  ctrl=[]
  for i in range(16):
   t=np.pi*i/8
   d=(.92 if step<.12 else 1.26)/step
   ctrl.append(ap(v,x+d*np.cos(t),y+d*np.sin(t),rad,step,scale))
  for label0,c,b in windows:
   val=band(w,flux,c,b)
   shifted=np.array([band(w,flux,c+q*2*b,b) for q in range(-18,19) if abs(q)>=3 and c+q*2*b>w[0]+2.35*b and c+q*2*b<w[-1]-2.35*b])
   spatial=np.array([band(w,a,c,b) for a in ctrl])
   shifted=shifted[np.isfinite(shifted)];spatial=spatial[np.isfinite(spatial)]
   f.append(dict(key=k,band=label0,r=rad,center=c,half=b,signal=val,spN=len(spatial),spMAD=mad(spatial),spMed=np.median(spatial),spTail=int(np.sum(abs(spatial)>=abs(val))),waveN=len(shifted),waveMAD=mad(shifted),waveTail=int(np.sum(abs(shifted)>=abs(val))),valid=np.isfinite(flux).mean(),x=x,y=y))
   if rad==rads[1]:
    print(k,label0,'flux / spMAD / spectralMAD / tails',np.round([val,mad(spatial),mad(shifted)],4),f[-1]['spTail'],len(spatial),f[-1]['waveTail'],len(shifted))
 records[k]=f
def calc():
 for prog,tag in [(13145,'comet'),(8213,'gs')]:
  paths=sorted(Path('raw').glob(f'jw{prog:05}*s3d.fits'))
  assert len(paths)==3
  vc,w,s,sc,xc,yc=load(paths[0])
  v,w,s,sc,x,y=load(paths[1]);b,w2,s2,sc2,_,_=load(paths[2]);assert np.allclose(w,w2)
  print(tag,x,y,s,'identical combined?',np.array_equal(v,vc,equal_nan=True))
  if tag=='comet':
   assert np.array_equal(v,vc,equal_nan=True)
   params=[[.2,.30,.4],[('CO2',4.265,.055),('CO',4.675,.09)],(1.1,2.6)]
   sample('atlas',v,w,s,sc,x,y,*params)
   sample('nod',b,w,s,sc,x,y,*params)
  else:
   params=[[.255,.34,.425],[('proposal',8.586,.0078),('stellar',2.121833*4.064,.0078)],(7.72,8.53)]
   sample('pablo',vc,w,s,sc,x,y,*params)
   sample('rawsky',v,w,s,sc,x,y,*params)
   lab,n=label(np.isfinite(b).mean(axis=0)>.8)
   regions=sorted([(np.sum(lab==i),i) for i in range(1,n+1)],reverse=True)[:2]
   for j,(size,i) in enumerate(regions):
    yy,xx=np.where(lab==i);sample('sky'+str(j),b,w2,s2,sc2,xx.mean(),yy.mean(),*params)
def geometry():
 geo={}
 for center in ['@-170','500@399']:
  url=orbit(center);p=Path('raw',center+'.json')
  f=json.load(open(p))['result'].split('$$SOE')[1].split('$$EOE')[0].strip().split(',')
  obj=SkyCoord(f[3],f[4],unit=(u.hourangle,u.deg))
  geo[center]=dict(ra=obj.ra.deg,dec=obj.dec.deg,sun=float(f[5]),obs=float(f[7]),radial=float(f[8]),url=url,sha256=digest(p),bytes=p.stat().st_size)
 a,b=geo.values();z=3.064
 sky=lambda t:SkyCoord(t['ra'],t['dec'],unit='deg')
 t=Time('2026-11-05T18:16:51',scale='utc')
 d=json.load(open(sys.argv[1]))['paths'][-1];i=(t.tdb.jd-d['start'])/2
 path=np.array(d['p'][0]);v=[np.interp(i,np.arange(len(path)),q) for q in path.T]
 light=a['obs']*499.00478384
 j=i-light/172800
 ret=np.linalg.norm([np.interp(j,np.arange(len(path)),q) for q in path.T])
 geo.update(light=light,ret=ret,jd=t.tdb.jd,sep=sky(a).separation(sky(b)).arcsec,centerOffset=sky(a).separation(sky(products[1])).arcsec,kmPerArc=a['obs']*149597870.7/206264.806,track=np.linalg.norm(v),z=z,age=Planck18.age(z).value,pc=Planck18.comoving_distance(z).value*1e6,sec=Planck18.lookback_time(z).to('s').value,lum=Planck18.luminosity_distance(z).value)
 print(geo['track'],a['sun'],geo['centerOffset'])
 return geo
if __name__=='__main__':
 calc()
 g=geometry()
 tests=[]
 for k in ['pablo','rawsky','sky0','sky1']:
  w,f=spectra[k].T
  sel=(w>=8.590)&(w<=8.594)
  row=dict(key=k,peak=float(np.nanmax(f[sel])),peakAt=w[sel][np.nanargmax(f[sel])],trials=[band(w,f,8.586,d) for d in (.0039,.0052,.0078,.0104)],stellar=[band(w,f,2.121833*4.064+d,.0078) for d in [-.004244,0,.004244]])
  tests.append(row)
 g['trials']=tests
 print('retarded:',g['ret'],tests)
 np.savez_compressed(root/'extractions.npz',**spectra)
 def clean(x):
  if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
  if isinstance(x,list):return [clean(v) for v in x]
  if isinstance(x,float) and not np.isfinite(x):return None
  return x
 data=dict(products=products,geo=g,maps=maps,records=records,spectra={k:[[round(w,6),round(f,5)] for w,f in a if np.isfinite(f) and ((k.split('.')[0] in ['atlas','nod'] and 3.7<w<5.12) or (8.51<w<8.71))] for k,a in spectra.items()})
 (root/'ifu.json').write_text(json.dumps(clean(data),default=float,allow_nan=False))
