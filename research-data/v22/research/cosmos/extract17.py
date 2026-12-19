from bar17 import *
def world(x,y,ctr):
 return ctr[0]-x/3600/np.cos(np.deg2rad(ctr[1])),ctr[1]-y/3600
def get(b):
 w,off,W,H,time=ch.info(b)
 y,x=np.mgrid[-150:151,-150:151]*.20
 ix,iy=w.all_world2pix(*world(x,y,(ra,dec)),0)
 lo=max(int(iy.min())-5,0);hi=min(int(iy.max())+6,H)
 index=off+4*W*lo;size=4*W*(hi-lo)
 raw=ch.chunk(b,index,size)
 a=np.frombuffer(raw,dtype='>f4').reshape(-1,W)
 step=np.linalg.norm(w.pixel_scale_matrix[0])*3600
 # Average subpixel samples to reduce aliasing.
 m=np.arange(-.08,.081,.040)
 uv=np.linalg.inv(w.pixel_scale_matrix)/3600
 z=np.zeros(x.shape)
 for i in m:
  for j in m:
   dx,dy=uv@[i,j];z+=map_coordinates(a,[iy-lo+dy,ix+dx],order=1,cval=np.nan)/len(m)**2
 d=dict(key=b,url=url(b),date=time,start=index,length=size,digest=hashlib.sha256(raw).hexdigest(),header_hash=hashlib.sha256(ch.chunk(b,0,115200)).hexdigest(),step=step,coverage=np.isfinite(z).mean())
 print('COVER',b,d['coverage'],flush=True);np.save(V/(b+'.npy'),z.astype('f4'));(V/(b+'.json')).write_text(json.dumps(d))
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as p:
  jobs=[p.submit(get,k) for k in filters if not (V/(k+'.npy')).exists()]
  for j in jobs:
   try:j.result()
   except Exception as ex:print('ERR',repr(ex),flush=True)
