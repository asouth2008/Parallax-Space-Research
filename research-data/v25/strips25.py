"""Range requests for the SCI strips only. Keep offsets and SHA-256."""
from astropy.io import fits
from astropy.wcs import WCS
from pathlib import Path
import json,subprocess,hashlib
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def fetch(url,path,start,stop):
 if not path.exists():
  subprocess.run(['curl','-fsSL','--max-filesize',str(stop-start),'--max-time','240','-r',f'{start}-{stop-1}',url,'-o',str(path)],check=True)
 assert path.stat().st_size==stop-start
def pull(b):
 name='jw07196-o001_t001_nircam_clear-'+b
 base='https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name='+name
 p=Path('work')/(b+'.head');s=Path('work')/(b+'.sci');cat=Path('raw')/(name+'_cat.ecsv')
 if not cat.exists():subprocess.run(['curl','-fsSL','--max-time','120',base+'_cat.ecsv','-o',str(cat)],check=True)
 fetch(base+'_i2d.fits',p,0,57600)
 h=fits.open(p);a=h[1];hdr=h[0].header
 assert a.name=='SCI' and a.header['BITPIX']==-32
 W=WCS(a.header);cx,cy=W.world_to_pixel_values(358.3124279167,22.10241111)
 n=2800 if b=='f115w' else 1400
 lo=int(cy)-n;hi=int(cy)+n+1
 off=a.fileinfo()['datLoc'];length=a.shape[1]*4
 r=dict(id=name+'_i2d.fits',url=base+'_i2d.fits',start=hdr['DATE-BEG'],end=hdr['DATE-END'],created=hdr['DATE'],context=hdr['CRDS_CTX'],pipeline=hdr['CAL_VER'],filter=b.upper(),program=7196,y0=lo,y1=hi,headerSHA=digest(p),headerBytes=57600,startByte=off+lo*length,stopByte=off+hi*length)
 fetch(r['url'],s,r['startByte'],r['stopByte'])
 r.update(sha256=digest(s),bytes=s.stat().st_size)
 Path('work/'+b+'.json').write_text(json.dumps(r))
 print(r,flush=True)
if __name__=='__main__':
 from concurrent.futures import ThreadPoolExecutor
 with ThreadPoolExecutor(2) as pool:list(pool.map(pull,['f115w','f277w']))
