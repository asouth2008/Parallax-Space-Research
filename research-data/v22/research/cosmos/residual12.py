from colors11 import *
from scipy.ndimage import map_coordinates
def run():
 rng=np.random.default_rng(388757)
 idx=[128,10,267,176,0,164]
 offsets=rng.uniform(-15,15,size=(6,1300,2))
 controls=np.stack([np.vstack([[0,0],d[np.linalg.norm(d,axis=1)>3][:1024]]) for d in offsets])
 base=q.iloc[idx].copy()
 data=[];stamps0=[]
 # The four Roman products share the same output projection. Sample every aperture on the same tangent grid.
 for k in [410,411,412,413]:
  p=P/manifest.name[k].replace('cat.parquet','coadd.asdf')
  with asdf.open(p) as f:
   v=f['roman'];w=v['meta']['wcs']
   src=np.array(v['data']).copy();wt=np.array(v['weight']);src[wt<=0]=np.nan
   coords=base[['w_ra','w_dec']].values
   for j,(ra,de) in enumerate(coords):
    u,t=w.invert(ra,de,with_bounding_box=False)
    rr0=np.s_[int(t)-2:int(t)+3,int(u)-2:int(u)+3]
    data.append(dict(name=base.name.iloc[j],frame=k,x=u,y=t,weight=np.nanmedian(wt[rr0]),err=np.nanmedian(v['err'][rr0])))
   a=coords[:,None,0]+controls[:,:,0]/(3600*np.cos(np.deg2rad(coords[:,None,1])));d=coords[:,None,1]+controls[:,:,1]/3600
   st=stamps(pd.DataFrame(dict(ra=a.ravel(),dec=d.ravel())),lambda a,d:w.invert(a,d,with_bounding_box=False),src)
   stamps0.append(st.reshape(6,1025,81,81)[:,0].copy())
   if k==410:results=[]
   results.append([analyze(st,r)['center_minus_ring'].reshape(6,1025) for r in [.25,.4]])
   del st,src,wt
   print('frame',k,flush=True)
 save('repeat_weights',pd.DataFrame(data))
 v=np.array(results);rows=[]
 for l,r in enumerate([.25,.4]):
  for j,name in enumerate(base.name):
   x,y=v[2:,l,j]-v[:2,l,j]
   a,b=x[1:],y[1:];ok=np.isfinite(a+b);a=a[ok];b=b[ok]
   print(name,r,x[0],y[0],np.std(a),np.std(b),np.corrcoef(a,b)[0,1],np.sum((abs(a)>=abs(x[0]))&(abs(b)>=abs(y[0]))),flush=True)
   rows.append(dict(name=name,radius=r,delta106=x[0],delta158=y[0],n=len(a),std106=np.std(a),std158=np.std(b),corr=np.corrcoef(a,b)[0,1],absolute_both=np.sum((abs(a)>=abs(x[0]))&(abs(b)>=abs(y[0]))),absolute158=np.sum(abs(b)>=abs(y[0]))))
 save('repeat_residual',pd.DataFrame(rows))
 np.savez('vault12/local_sky.npz',offsets=controls,signal=v,grids=np.stack(stamps0),names=base.name.to_numpy(str))
if __name__=='__main__':run()
