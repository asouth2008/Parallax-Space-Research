from skynodes import *
from galaxy18 import *
import chunks16 as ch
ch.V=V
ra,dec=pts['ngc1317']
def world(x,y):return ra-x/3600/np.cos(np.radians(dec)),dec-y/3600
def url(b):return mast+'mast:JWST/product/'+b+'_i2d.fits'
ch.url=url
def get(b):
 w,off,W,H,time=ch.info(b)
 y,x=np.mgrid[-180:181,-180:181]*.2
 ix,iy=w.all_world2pix(*world(x,y),0)
 lo=max(int(iy.min())-8,0);hi=min(int(iy.max())+9,H)
 index=off+4*W*lo;size=4*W*(hi-lo)
 raw=ch.chunk(b,index,size)
 a=np.frombuffer(raw,dtype='>f4').reshape(-1,W)
 step=np.linalg.norm(w.pixel_scale_matrix[0])*3600
 m=np.arange(-.08,.081,.04)
 uv=np.linalg.inv(w.pixel_scale_matrix)/3600
 z=np.zeros(x.shape)
 for i in m:
  for j in m:
   dx,dy=uv@[i,j];z+=map_coordinates(a,[iy-lo+dy,ix+dx],order=1,cval=np.nan)/len(m)**2
 d=dict(key=b,url=url(b),date=time,start=index,length=size,digest=hashlib.sha256(raw).hexdigest(),header_hash=hashlib.sha256(ch.chunk(b,0,115200)).hexdigest(),step=step,coverage=np.isfinite(z).mean())
 print('COVER',b,d['coverage'],z[180,180],np.nanpercentile(z,[5,95]),flush=True)
 np.save(V/(b+'.npy'),z.astype('f4'));(V/(b+'.json')).write_text(json.dumps(d))
def names():
 return read('ngc1317JWST').query('calib_level==3').obs_id.tolist()
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as p:
  jobs=[p.submit(get,k) for k in names()[::-1] if not (V/(k+'.npy')).exists()]
  for j in jobs:
   try:j.result()
   except Exception as ex:print('ERR',repr(ex),flush=True)
