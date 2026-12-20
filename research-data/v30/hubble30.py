"""WFPC2 SCI strips and WCS, with local extraction if the full file is available."""
from fetch30 import *
import numpy as np, warnings,io
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
def readpart(name,start,end,ext):
 dest=R/(name+ext)
 if dest.exists():return dest
 for q in [R/name]:
  if q.exists() and q.stat().st_size>=end:
   with q.open('rb') as fh:
    fh.seek(start);dest.write_bytes(fh.read(end-start))
   return dest
 for url in ['https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/'+name,'https://mast.stsci.edu/search/hst/api/v0.1/retrieve_product?product_name='+name]:
  p=get(dest.name,url,['-r',f'{start}-{end-1}','--max-filesize',str(end-start)],145)
  if p and p.stat().st_size==end-start:return p
 raise ValueError(name)
def read(r):
 name=r['obs_id']+'_drz.fits';p=readpart(name,0,120960,'.hdr')
 f=fits.open(p);i=f[1];w=WCS(i.header);x,y=map(float,w.world_to_pixel_values(202.918,36.46999))
 assert i.name=='SCI' and i.header['BITPIX']==-32
 a,b=int(y)-125,int(y)+126;u=i.fileinfo()['datLoc']+a*i.shape[1]*4;v=u+(b-a)*i.shape[1]*4
 z=readpart(name,u,v,'.sci')
 m=np.fromfile(z,dtype='>f4').reshape(b-a,i.shape[1])
 print(name,x,y,np.nanpercentile(m[:,int(x)-100:int(x)+101],[1,50,98,100]))
 data=dict(id=name,x=x,y=y,headerBytes=p.stat().st_size,head=sha(p),byte0=u,byte1=v,sha256=sha(z),y0=a,unit=i.header['BUNIT'],created=f[0].header['DATE'],exp=f[0].header['EXPTIME'],filter=r['filters'],scale=w.proj_plane_pixel_scales()[0].value*3600)
 (R/(name+'.meta')).write_text(json.dumps(data))
if __name__=='__main__':
 with ThreadPoolExecutor(3) as e:list(e.map(read,[r for r in json.load(open('raw/hst.json'))['data'] if r['filters']!='detection']))
