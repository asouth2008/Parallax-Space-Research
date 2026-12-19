from fetch16 import *
import requests,numpy as np,hashlib
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import concurrent.futures
def url(b):
 return mast+'mast:JWST/product/jw01256-o001_t001_nircam_clear-'+b+'_i2d.fits'
def chunk(b,x,l):
 k=V/(b+'_'+str(x)+'_'+str(l)+'.bin')
 if k.exists():return k.read_bytes()
 with requests.get(url(b),headers={'Range':f'bytes={x}-{x+l-1}'},stream=True,timeout=160) as r:
  print(b,x,r.status_code,r.headers.get('Content-Length'),r.headers.get('Content-Range'),flush=True)
  if r.status_code==206:
   data=r.content;assert len(data)==l and r.headers['Content-Range'].startswith('bytes '+str(x)+'-');k.write_bytes(data);return data
  if x==0 and r.status_code==200:
   data=next(r.iter_content(l));k.write_bytes(data);return data
  raise ValueError(r.status_code)
def info(b):
 import io
 with fits.open(io.BytesIO(chunk(b,0,115200)),ignore_missing_end=True) as h:
  w=WCS(h[1].header).celestial;off=h[1].fileinfo()['datLoc'];width=h[1].header['NAXIS1'];height=h[1].header['NAXIS2']
  print(b,off,width,height,h[1].header['BITPIX'],h[1].header['BUNIT'],w.all_world2pix(83.7975,-5.40722,0),flush=True)
  return w,off,width,height,h[0].header['DATE-BEG']
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(5) as e:list(e.map(info,['f277w','f300m','f335m','f212n','f187n']))
