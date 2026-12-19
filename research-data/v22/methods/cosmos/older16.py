from skynodes import *
from other16 import old
from fetch16 import V
import io,requests,concurrent.futures
from img15 import world,peaks,reg
def get(k):
 def part(o,n):
  dest=V/(k+'.'+str(o)+'.bin')
  if dest.exists():return dest.read_bytes()
  if (V/k).exists():
   with (V/k).open('rb') as f:f.seek(o);raw=f.read(n)
  else:
   with requests.get(old()[k],headers={'Range':f'bytes={o}-{o+n-1}'},timeout=75,stream=True) as r:
    if r.status_code!=206:raise ValueError(str(r.status_code))
    raw=r.content
  assert len(raw)==n;dest.write_bytes(raw)
  return raw
 header=part(0,144000);f=fits.open(io.BytesIO(header))
 h=f[1].header;w=WCS(h).celestial;off=f[1].fileinfo()['datLoc'];width=h['NAXIS1'];height=h['NAXIS2']
 yg,xg=np.mgrid[-400:401:10,-400:401:10]*.05
 x,y=w.all_world2pix(*world(-xg,-yg),0)
 yy,xx=np.mgrid[0:801,0:801]/10
 x,y=[map_coordinates(a,[yy,xx],order=1) for a in [x,y]]
 lo=max(int(y.min())-2,0);hi=min(int(y.max())+3,height)
 raw=part(off+4*width*lo,4*width*(hi-lo))
 a=np.frombuffer(raw,dtype='>f4').reshape(-1,width)
 factor=h['PHOTFLAM']*h['PHOTPLAM']**2/2.99792458e18*1e29/(abs(np.linalg.det(w.pixel_scale_matrix))*3600**2)
 z=map_coordinates(a,[y-lo,x],order=1,cval=np.nan)*factor
 z[z==0]=np.nan
 band='hst' if '606w' in k else 'red'
 ref=pd.read_csv('records/wfi_catalog.csv');ref=ref[ref.band=='f062'][['e','n']].values
 shift,n,m=reg(peaks(z),ref)
 t=pd.read_csv('records/optical_stars.csv')
 i,j=np.mgrid[-11:12,-11:12]
 cut=map_coordinates(z,[400-(t.n.values[:,None,None]-shift[1])/.05+i,400-(t.e.values[:,None,None]-shift[0])/.05+j],order=1,cval=np.nan)
 key=band+k.split('_')[2]
 meta=dict(id=key,product=k,url=old()[k],band=band,day=f[0].header['DATE-OBS'],index=off+4*width*lo,length=len(raw),sha256=hashlib.sha256(raw).hexdigest(),header_hash=hashlib.sha256(header).hexdigest(),east=shift[0],north=shift[1],matches=n,median_sep=m)
 print(key,n,m,shift,np.isfinite(cut[0]).mean(),np.isfinite(cut).mean(),flush=True)
 return key,meta,cut
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(4) as e:
  jobs=[e.submit(get,k) for k in old() if 'total' not in k]
  rows=[];ims={}
  for j in concurrent.futures.as_completed(jobs):
   try:k,r,a=j.result();rows.append(r);ims[k]=a
   except Exception as err:print('FAIL',repr(err),flush=True)
  np.savez_compressed(V/'early.npz',**ims);save('earlier_frames',pd.DataFrame(rows))
