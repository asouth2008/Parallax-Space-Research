from extra20 import *
import chunks16 as ch
ch.V=V
def url(k):return mast+"mast:JWST/product/"+k+"_i2d.fits"
ch.url=url
centers={k:(*pts[k],200,.049) for k in ["arches","pistol"]}
def world(x,y,n):
 a,b,*_=centers[n];return a-x/3600/np.cos(np.radians(b)),b-y/3600
def wlist(n):
 a=read(n+"JWST");return [k for k in a[(a.calib_level==3)&a.instrument_name.str.contains("IMAGE")&(a.dataRights=="PUBLIC")].obs_id if k.endswith(("f212n","f323n","f480m"))]
def get(n,b):
 w,off,W,H,time=ch.info(b)
 a,c,N,sp=centers[n];y,x=np.mgrid[-N:N+1,-N:N+1]*sp
 dx0,dy0={"jw01939-o001":(-259,-342),"jw01939-o004":(176,-141),"jw01306-o001":(212,49)}.get(b[:12],(0,0)) if b.endswith(("f182m","f212n")) else (0,0)
 x-=dx0*sp;y-=dy0*sp
 ix,iy=w.all_world2pix(*world(x,y,n),0)
 lo=max(int(iy.min())-5,0);hi=min(int(iy.max())+6,H)
 idx=off+4*W*lo;size=4*W*(hi-lo)
 if size>280000000 or size<=0:print('skip',b,size);return
 raw=ch.chunk(b,idx,size);source=np.frombuffer(raw,dtype='>f4').reshape(-1,W)
 step=np.linalg.norm(w.pixel_scale_matrix[0])*3600
 uv=np.linalg.inv(w.pixel_scale_matrix)/3600
 z=np.zeros(x.shape);m=[0] if sp<.06 else [-.036,0,.036]
 for i in m:
  for j in m:
   dx,dy=uv@[i,j];z+=map_coordinates(source,[iy-lo+dy,ix+dx],order=1,cval=np.nan)/len(m)**2
 d=dict(coarse_x=dx0,coarse_y=dy0,field=n,key=b,url=url(b),date=time,start=idx,length=size,digest=hashlib.sha256(raw).hexdigest(),header_hash=hashlib.sha256(ch.chunk(b,0,115200)).hexdigest(),step=step,coverage=np.isfinite(z).mean())
 print('COVER',b,time,round(d['coverage'],4),np.round(np.nanpercentile(z,[5,95]),2),flush=True)
 np.save(V/(b+'.npy'),z.astype('f4'));(V/(b+'.json')).write_text(json.dumps(d))
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as p:
  jobs=[p.submit(get,n,b) for n in centers for b in wlist(n) if not (V/(b+'.npy')).exists()]
  for j in jobs:
   try:j.result()
   except Exception as e:print('ERR',repr(e),flush=True)
