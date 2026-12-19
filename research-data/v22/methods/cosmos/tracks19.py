from skynodes import *
from scipy.ndimage import gaussian_filter,maximum_filter
V=Path('vault19')
meta=sorted([json.loads(p.read_text()) for p in V.glob('*.json') if p.stem.startswith(('jw','sgr'))],key=lambda a:a['date'])
from pixels19 import read as decode_planes
if not (V/'sky.xz').exists() and not (V/'planes.npz').exists():np.savez_compressed(V/'planes.npz',**{r['key']:np.load(V/(r['key']+'.npy')) for r in meta if r['coverage']>0})
A=decode_planes() if (V/'sky.xz').exists() else dict(np.load(V/'planes.npz'))
dates={r['key']:Time(r['date']).jyear for r in meta}
def keys(n,f):return [r['key'] for r in meta if r['field']==n and r['key'].endswith(f) and r['coverage']>0]
def peaks(z,cut):
 m=gaussian_filter(np.nan_to_num(z),.72);p=[]
 for y,x in np.argwhere((m==maximum_filter(m,5))&(m>cut)):
  if min(x,y,400-x,400-y)<5:continue
  b=z[y-3:y+4,x-3:x+4].astype(float)
  if not np.isfinite(b).all():continue
  bg=np.median(np.r_[b[[0,-1]].ravel(),b[1:-1,[0,-1]].ravel()])
  s=b[3,3]-bg
  if s<max(cut,abs(bg)*.38):continue
  X,Y=np.meshgrid(np.arange(-3,4),np.arange(-3,4));u=v=0
  for i in range(5):
   w=(b-bg).clip(0)*np.exp(-((X-u)**2+(Y-v)**2)/(2*1.18**2))
   u=(X*w).sum()/w.sum();v=(Y*w).sum()/w.sum()
  if u*u+v*v<1.3:p.append((x+u,y+v,s))
 return np.array(sorted(p,key=lambda r:-r[2]))
def transform(p,M):return p[:,:2]@M[:,:2].T+M[:,2]
def mutual(a,b,r):
 d,k=cKDTree(b[:,:2]).query(a[:,:2]);i=np.where((cKDTree(a[:,:2]).query(b[k,:2])[1]==np.arange(len(a)))&(d<r))[0];return i,k[i]
def align(p,q,lim=30):
 x,y=p[:500,:2],q[:500,:2]
 hist=np.histogramdd((x[:,None,:]-y[None,:,:]).reshape(-1,2),bins=[np.arange(-lim-.5,lim+1)]*2)[0]
 off=np.array(np.unravel_index(gaussian_filter(hist,1).argmax(),hist.shape))-lim
 M=np.column_stack((np.eye(2),off))
 for l in [2.8,1.8,1.3,1.1,1]:
  t=transform(q,M);i,j=mutual(p,t,l)
  d=np.linalg.norm(p[i,:2]-t[j],axis=1)
  keep=d<=max(.18,np.median(d)*2.5);i,j=i[keep],j[keep]
  M=np.linalg.lstsq(np.column_stack((q[j,:2],np.ones(len(j)))),p[i,:2],rcond=None)[0].T
 return M,len(i),np.median(d)
def series():
 ps={};tt=[];reg=[];rows=[];res={};warp={};samp=[]
 for f in ['f212n','f182m']:
  ids=keys('sgr',f);t=np.array([dates[k] for k in ids]);t-=t.mean()
  for k in ids:
   p=peaks(A[k],95 if f=='f212n' else 44)
   if not ps:ref=p
   M,N,scatter=align(ref,p);q=transform(p,M);ps[k]=np.c_[q,p[:,2]]
   warp[k]=M
   print(k,len(p),N,np.round(M[:,2],3),round(scatter,3))
   reg.append([k,len(p),N,scatter,*M.ravel()])
   samp.extend([[k,i+1,*v,*w] for i,(v,w) in enumerate(zip(p,q))])
  if f=='f212n':ids=ids[:3];t=t[:3];t-=t.mean()
  first=ps[ids[0]];indices=np.full((len(first),len(ids)),-1,int)
  for a,k in enumerate(ids):
   i,j=mutual(first,ps[k],2.15);indices[i,a]=j
  result=[]
  for i,idx in enumerate(indices):
   if min(idx)<0:continue
   g=np.array([ps[k][j] for j,k in zip(idx,ids)])
   z=g[:,:2];center=z.mean(axis=0);vel=(t@z)/(t@t);rms=np.sqrt(np.mean(np.sum((z-center-np.outer(t,vel))**2,axis=1)))
   result.append([i+1,*z[0],*(-35*vel),rms*35,g[:,2].max()/g[:,2].min()])
   rows.extend([[f,i+1,k,j+1] for j,k in zip(idx,ids)])
  d=pd.DataFrame(result,columns=['track','x','y','east','north','rms','ratio']);res[f]=d
  print(len(d),d[['rms','ratio']].median())
 save('nucleus_peaks',pd.DataFrame(samp,columns='product peak x y contrast ref_x ref_y'.split()))
 save('nucleus_links',pd.DataFrame(rows,columns='band track product peak'.split()))
 save('nucleus_frames',pd.DataFrame(reg,columns='product peaks inliers med_px xx xy tx yx yy ty'.split()))
 b,a=res.values()
 save('nucleus_fits',pd.concat([g.assign(band=f) for f,g in res.items()]))
 i,j=mutual(a[['x','y']].values,b[['x','y']].values,.85)
 d=pd.concat([a.iloc[i].reset_index(drop=True),b.iloc[j].reset_index(drop=True).add_suffix('_b')],axis=1)
 d['delta']=np.hypot(d.east-d.east_b,d.north-d.north_b);d['mu']=np.hypot(d.east,d.north)
 d['km_s']=d.mu*4.74047*8.277
 d['screen']=(d.rms<4)&(d.rms_b<4)&(d.ratio<1.65)&(d.ratio_b<1.65)
 d['keep']=d.screen&(d.delta<2)
 print(len(d),sum(d.screen),sum(d.keep),d[d.screen].delta.quantile([.5,.9]));print(d[d.keep].nlargest(5,'mu').round(2).to_string(index=False))
 return d,warp
if __name__=='__main__':series()
