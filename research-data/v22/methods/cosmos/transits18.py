from skynodes import *
from photo18 import V,targets,ids
from scipy.ndimage import map_coordinates
def extract():
 meta=[];img={}
 events=pd.read_csv(R/'cluster_events.csv')
 for n in ids:
  host='Kepler-'+str(n);p=pd.read_csv(R/'planets.csv').query('hostname==@host').iloc[0]
  for k,url in targets(n).items():
   with fits.open(V/k) as h:
    q=h[0].header['QUARTER'];w=WCS(h[2].header).celestial
    x,y=w.all_world2pix(p.ra,p.dec,0);t=h[1].data
    good=(t['QUALITY']==0)&np.isfinite(t['TIME'])
    b=t['TIME'][good];f=t['FLUX'][good].astype(float);j,i=np.indices(f.shape[1:])
    e=(i-x)*w.pixel_scale_matrix[0,0]+(j-y)*w.pixel_scale_matrix[0,1]
    a=(i-x)*w.pixel_scale_matrix[1,0]+(j-y)*w.pixel_scale_matrix[1,1]
    ev=events[(events.host==host)&(events.quarter==q)]
    key=f'k{n}_{q}';img[key+'geom']=np.stack([e*3600,a*3600,h[2].data])
    for l,r in ev.iterrows():
     dt=(b-r.t_bkjd)*24
     t0=(dt<-4)&(dt>-12);t1=(dt>4)&(dt<12);inside=abs(dt)<p.pl_trandur*.4
     if min(t0.sum(),t1.sum())<8 or inside.sum()<4:continue
     # Vectorized linear detrending for the individual pixels.
     ok=t0|t1;z=np.stack([np.ones(ok.sum()),dt[ok]]).T
     yh=np.linalg.pinv(z)@f[ok].reshape(ok.sum(),-1)
     pred=(np.array([1,dt[inside].mean()])@yh).reshape(f.shape[1:])
     drop=pred-f[inside].mean(0)
     img[f'e{l}']=np.stack([pred,drop]).astype('f4')
    meta.append(dict(host=host,quarter=q,key=key,file=k,url=url,digest=hashlib.file_digest((V/k).open('rb'),'sha256').hexdigest(),x=float(x),y=float(y),shape=str(i.shape)))
 np.savez_compressed(V/'tpf.npz',**img);save('target_inputs',pd.DataFrame(meta))
def solve():
 events=pd.read_csv(R/'cluster_events.csv');m=pd.read_csv(R/'target_inputs.csv')
 stream=np.load(V/'tpf.npz');rows=[];summary=[];data={}
 for n in [66,67]:
  host='Kepler-'+str(n);ne=np.array([.86,2.55] if n==66 else [-3.214,-1.515])
  for phase in [0,-.25,.25]:
   vec=[]
   for rec in m[m.host==host].itertuples():
    ik=events.index[(events.host==host)&(events.quarter==rec.quarter)&(events.phase==phase)]
    im=[stream[f'e{i}'] for i in ik if f'e{i}' in stream]
    if not im:continue
    e,a,mask=stream[rec.key+'geom'];bg,drop=np.nanmean(im,0)
    # Fit a common shape at the host or shifted to the line-of-sight neighbor.
    valid=(mask>0)&(np.hypot(e,a)<6)&np.isfinite(bg+drop)
    mat=np.array([[e[0,1]-e[0,0],e[1,0]-e[0,0]],[a[0,1]-a[0,0],a[1,0]-a[0,0]]])
    dx,dy=np.linalg.solve(mat,ne);y,x=np.indices(bg.shape)
    norm=lambda x:x/np.linalg.norm(x)
    t=np.nan_to_num(bg).clip(0);t[np.hypot(e,a)>6]=0
    u=norm(t[valid]);v=norm(map_coordinates(t,[y-dy,x-dx],order=1,mode='grid-constant')[valid])
    base=np.linalg.norm(bg[valid]);l=drop[valid]/base*1e6
    score=float(l@u);alt=float(l@v)
    rows.append(dict(host=host,phase=phase,quarter=rec.quarter,events=len(im),host_projection=score,neighbor_projection=alt,contrast=score-alt,template_dot=u@v))
    vec.append((len(im),score,alt))
    if phase==0:
     data[rec.key]=dict(d=np.round(np.nan_to_num(drop)*1e6/base,2).tolist(),b=np.round(np.nan_to_num(bg)/base,5).tolist(),x=rec.x,y=rec.y,dx=dx,dy=dy,mask=valid.astype(int).tolist())
   z=np.array(vec);m0=z[:,0];mean=np.average(z[:,1:],weights=m0,axis=0)
   rng=np.random.default_rng(2018+n);ix=rng.integers(len(vec),size=(5000,len(vec)))
   diff=z[:,1]-z[:,2];low,high=np.percentile((diff[ix]*m0[ix]).sum(1)/m0[ix].sum(1),[2.5,97.5])
   summary.append(dict(host=host,phase=phase,events=int(m0.sum()),quarters=len(z),wins=(diff>0).sum(),host_projection=mean[0],neighbor_projection=mean[1],contrast=mean[0]-mean[1],lo=low,hi=high))
 return pd.DataFrame(rows),pd.DataFrame(summary),data
if __name__=='__main__':
 extract();d,s,v=solve();save('target_test',d);save('target_summary',s);print(s.round(1).to_string(index=False))
