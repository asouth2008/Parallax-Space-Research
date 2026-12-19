from chunks16 import *
from roman16 import sky,photo
import pandas as pd
bands='f187n f212n f277w f300m f335m f360m f140m f182m'.split()
def grab(b):
 w,off,width,height,date=info(b)
 a,c=np.mgrid[-150:151,-150:151]*.05
 x,y=w.all_world2pix(*sky(-c,-a),0)
 start=int(y.min())-3;end=int(y.max())+4;index=off+4*width*start;size=4*width*(end-start)
 raw=chunk(b,index,size)
 arr=np.frombuffer(raw,dtype='>f4').reshape(-1,width)
 z=map_coordinates(arr,[y-start,x],order=1,cval=np.nan)
 photo(z,b)
 return b,z,dict(id=b,url=url(b),date_begin=date,range_start=index,range_bytes=size,sha256=hashlib.sha256(raw).hexdigest(),header_hash=hashlib.sha256(chunk(b,0,115200)).hexdigest(),pix=np.linalg.norm(w.pixel_scale_matrix[0])*3600,valid=np.isfinite(z).mean())
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(5) as e:
  jobs=[e.submit(grab,b) for b in bands];rows=[];imgs={}
  for job in concurrent.futures.as_completed(jobs):
   try:
    b,z,r=job.result();imgs[b]=z;rows.append(r)
   except Exception as ex:print('FAIL',ex,flush=True)
 np.savez_compressed(V/'webb.npz',**imgs)
 pd.DataFrame(rows).sort_values('id').to_csv('records/disk_webb.csv',index=False)
