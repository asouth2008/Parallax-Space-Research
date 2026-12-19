"""Public JWST calibrated SCI strips, paired Pegasus catalogs and comet IFUs."""
from astropy.io import fits
from astropy.wcs import WCS
from pathlib import Path
import json,subprocess,hashlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
base='https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name='
def get(url,p,lo=None,hi=None):
 if not p.exists():
  parts=['-r',f'{lo}-{hi-1}','--max-filesize',str(hi-lo)] if lo!=None else []
  tmp=p.with_suffix(p.suffix+'.part')
  subprocess.run(['curl','--max-time','210','-fsSL',*parts,url,'-o',str(tmp)],check=True)
  if hi!=None:assert tmp.stat().st_size==hi-lo
  tmp.rename(p)
def web(b):
 stem='jw07119-o001_t001_nircam_clear-'+b
 name=stem+'_i2d.fits'
 cat=Path('raw',stem+'_cat.ecsv')
 get(base+cat.name,cat)
 fetch(base+name,name,b,7119)
def fetch(url,name,b,prog):
 size=57600 if prog!=16916 else 345600
 head=Path('raw',b+('.hdr' if prog==7119 else '.head'));s=Path('raw',b+'.dat')
 get(url,head,0,size)
 h=fits.open(head);a=h[1];hdr=h[0].header
 assert a.name=='SCI' and a.header['BITPIX']==-32
 w=WCS(a.header);x,y=w.world_to_pixel_values(358.3124279167,22.10241111)
 n=int(np.ceil(95/(w.proj_plane_pixel_scales()[0].value*3600)))
 lo=max(0,int(y)-n);hi=min(a.shape[0],int(y)+n+1)
 print(name,x,y,a.shape,lo,hi,flush=True)
 assert 0<x<a.shape[1] and lo<y<hi
 off=a.fileinfo()['datLoc'];length=a.shape[1]*4
 r=dict(id=name,url=url,start=hdr.get('DATE-BEG',hdr.get('EXPSTART')),end=hdr.get('DATE-END',hdr.get('EXPEND')),created=hdr.get('DATE'),context=hdr.get('CRDS_CTX'),pipeline=hdr.get('CAL_VER',hdr.get('CAL_VER')),filter=b.upper(),program=prog,y0=lo,y1=hi,headerSHA=digest(head),headerBytes=size,startByte=off+lo*length,stopByte=off+hi*length,unit=a.header['BUNIT'],exp=hdr.get('EFFEXPTM',hdr.get('EXPTIME')))
 get(url,s,r['startByte'],r['stopByte'])
 r.update(sha256=digest(s),bytes=s.stat().st_size)
 Path('raw/'+b+'.json').write_text(json.dumps(r))
 print(b,r['bytes'],r['start'],flush=True)
def download(k):
 try:
  if k=='7196':
   name='jw07196-o001_t001_nircam_clear-f277w_i2d.fits'
   fetch(base+name,name,'old277',7196)
  elif k in ('f606w','f814w'):hubble(k)
  elif k.startswith('f'):web(k)
  else:get(base+k,Path('raw',k));print(k,Path('raw',k).stat().st_size,flush=True)
 except Exception as e:print(k,str(e)[:150],flush=True)
def hubble(b):
 name='hst_16916_03_acs_wfc_'+b+'_jeu203_drc.fits'
 url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/'+name
 fetch(url,name,b,16916)
if __name__=='__main__':
 with ThreadPoolExecutor(5) as pool:list(pool.map(download,['7196','jw13145-c1000_t001_nirspec_prism-clear_s3d.fits','f606w','f814w','f090w','f150w','f277w','jw13145-o001_t001_nirspec_prism-clear_s3d.fits','jw13145-o002_t002_nirspec_prism-clear_s3d.fits']))
