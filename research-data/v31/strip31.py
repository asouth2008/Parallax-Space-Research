"""Read public MAST header blocks and calibrated SCI/WHT cutouts at fixed sky points."""
from fetch31 import *
import warnings,io,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
R=Path('raw');O=Path('out')
def part(name,tag,u,lo,hi):
 p=R/(name+tag)
 if not p.is_file():get(p.name,u,['-r',f'{lo}-{hi-1}','--max-filesize',str(hi-lo)],240)
 if not p.exists():
  alt='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/'+name+'_i2d.fits'
  for url in [alt,u]:
   if get(p.name,url,['-r',f'{lo}-{hi-1}','--max-filesize',str(hi-lo)],260):break
 if not p.exists() or p.stat().st_size!=hi-lo:raise ValueError('range failed '+p.name)
 return p
def camera(k,x,y,r,weight=True):
 u='https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name='+k+'_i2d.fits'
 h=part(k,'.hdr',u,0,57600)
 f=fits.open(h);a=f[1];hdr=f[0].header;w=WCS(a.header);X,Y=map(float,w.world_to_pixel_values(x,y));nx=a.shape[1]
 meta=dict(id=k+'_i2d.fits',ra=x,dec=y,url=u,head=sha(h),headerBytes=57600,unit=a.header['BUNIT'],context=hdr['CRDS_CTX'],version=hdr['CAL_VER'],start=hdr['DATE-BEG'],end=hdr['DATE-END'],created=hdr['DATE'],x=X,y=Y,shape=a.shape,scale=w.proj_plane_pixel_scales()[0].value*3600)
 print(k,round(X),round(Y),a.shape,round(meta['scale'],4),flush=True)
 assert 0<X<nx and 0<Y<a.shape[0] and a.name=='SCI' and a.header['BITPIX']==-32
 n=int(np.ceil(r/meta['scale']));j=max(0,int(Y)-n);e=min(a.shape[0],int(Y)+n+1)
 off=a.fileinfo()['datLoc'];z=off+a.fileinfo()['datSpan']
 meta.update(y0=j,y1=e)
 for ext in ['sci','wht'] if weight else ['sci']:
  if ext=='wht':
   for num in range(4):
    hh=part(k,'.ext'+str(num)+('_full' if num>1 and prev>1 else ''),u,z,z+5760);q=fits.Header.fromfile(hh)
    meta['extension'+str(num)]=[z,sha(hh),q['EXTNAME']]
    off=z+len(q.tostring());z=off+2880*((abs(q['BITPIX'])//8*q['NAXIS1']*q['NAXIS2']*q.get('NAXIS3',1)+2879)//2880)
    prev=q.get('NAXIS3',1)
    if q['EXTNAME']=='WHT':break
   assert q['EXTNAME']=='WHT' and q['BITPIX']==-32 and q['NAXIS1']==nx and q['NAXIS2']==a.shape[0]
  start=off+4*nx*j;end=off+4*nx*e
  m=part(k,'.'+ext,u,start,end)
  meta[ext]=[start,end,sha(m)]
  (R/(k+'.meta')).write_text(json.dumps(meta,default=float))
def requests():
 for b in ['187n','150w','200w','300m']:
  yield 'jw01783-o003_t009_nircam_clear-f'+b,202.46538,47.20289,73
 yield 'jw01783-o007_t018_miri_f770w',202.46538,47.20289,73
 yield 'jw03435-o002_t001_miri_f2100w',202.46538,47.20289,73
 for a in [49,50]:
  for b in ['444w','200w']:yield f'jw08527-o0{a}_t003_nircam_clear-f'+b,350.25,58.2011111111,46
 for q in json.load(open(R/'webb.json'))['data']:
  if q['proposal_id'] in ('12786','9371','9226','9111') and q['target_name'] not in ['Pa30-bkg','Pa30-5']:
   yield q['obs_id'],q['s_ra'],q['s_dec'],30,False
def run(t):
 try:camera(*t)
 except Exception as e:print('error',t[0],type(e).__name__,str(e)[:140],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(7) as e:list(e.map(run,requests()))
