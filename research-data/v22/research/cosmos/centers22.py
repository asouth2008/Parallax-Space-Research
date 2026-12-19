from skynodes import *
from scipy.ndimage import gaussian_filter
from scipy.stats import binned_statistic_2d
D=Path('vault22')
from brick21 import img
def centers():
 P=pd.concat([pd.read_csv(D/'fine.csv'),pd.read_csv('vault21/peaks.csv')],ignore_index=True)


 b=pd.read_csv(R/'brick_stars.csv').set_index('id')
 f=np.load(D/'stamps.npz');t=pd.read_csv(D/'positions.csv').reset_index().merge(pd.read_csv(R/'brick_native.csv'),on=['visit','id']);out=[];cal=[]
 t=t[t.ok]
 for key,a in t.groupby('visit'):
  if a.chip.iloc[0]!=11:continue
  idx=a['index'].values;ids=a.id.values
  z=f['img'][idx].astype(float);z[f['dq'][idx]&3!=0]=np.nan
  Y,X=np.mgrid[-7:8,-7:8];x=X[None]+(a.x.round()-a.x).values[:,None,None];y=Y[None]+(a.y.round()-a.y).values[:,None,None]
  d=np.hypot(x,y);sky=(d>3)&(d<5.45);bg=np.nanmedian(np.where(sky,z,np.nan),axis=(1,2))
  norm=(z-bg[:,None,None])/a.large.values[:,None,None]
  for parity in [0,1]:
   ok=(ids%2!=parity)&(~np.isin(ids,[22,24,68]))
   use=ok[:,None,None]&np.isfinite(norm);bins=np.arange(-4.625,4.75,.25)
   m=binned_statistic_2d(y[use],x[use],norm[use],statistic='median',bins=(bins,bins))[0]
   m=gaussian_filter(np.nan_to_num(m),.67)/np.maximum(.01,gaussian_filter(np.isfinite(m).astype(float),.67))
   model=lambda u,v:map_coordinates(m,[18+4*v,18+4*u],order=3,cval=0)
   J=np.linalg.lstsq(np.c_[b.loc[ids,['x','y']].values,np.ones(len(a))],a[['x','y']].values,rcond=None)[0][:2]
   for i in np.where(ids%2==parity)[0]:
    if ids[i] not in [22,24,68]:continue
    h=P[(P.id==ids[i])&(P.band==(182 if a.band.iloc[i]==184 else 212))].sort_values('rank')
    offsets=-(h[['east','north']].values/.088)@J if ids[i] in [22,24,68] else np.zeros((1,2))
    use=(d[i]<4.7)&np.isfinite(z[i]);u,v,Z=x[i][use],y[i][use],z[i][use]
    for dx in np.arange(-2,3)*.15:
     for dy in np.arange(-2,3)*.15:
      M=np.array([model(u-x1-dx,v-y1-dy) for x1,y1 in offsets]+[np.ones_like(u),u,v]).T
      w=np.ones(len(Z))
      for _ in range(4):
       beta=np.linalg.lstsq(M*w[:,None],Z*w,rcond=None)[0];res=Z-M@beta
       w=np.minimum(1.,2.5*max(a.noise.iloc[i],1.4826*np.median(abs(res)))/np.maximum(abs(res),.01))
      out.append([ids[i],key,a.band.iloc[i],a.late.iloc[i],dx,dy,*beta[:4],np.median(abs(res))])
 p=pd.DataFrame(out,columns='id visit band late dx dy flux b c d residual'.split());save('brick_shift',p)
 t=pd.read_csv(R/'brick_core.csv')
 for (n,band),g in p.groupby(['id','band']):
  base=t[(t.id==n)&(t.band==band)&(t.chip==11)&t.late&(t.model=='slope')].change.iloc[0]
  for extent in [.15,.3]:
   k=g[(abs(g.dx)<=extent)&(abs(g.dy)<=extent)]
   h=k[k.late];e=k[~k.late]
   def zero(v):return v[(v.dx==0)&(v.dy==0)].iloc[0]
   factor=(1+base/100)*zero(e).flux/zero(h).flux
   def contrast(col):
    return 100*(factor*h[col].values[:,None]/e[col].values[None,:]-1)
   c=contrast('flux');neighbors=[100*(factor*zero(h)[i]/zero(e)[i]-1) for i in 'bcd']
   cal.append([n,band,extent,c.size,c.min(),c.max(),np.median(c),np.sum(c<0),base,*neighbors])
 o=pd.DataFrame(cal,columns='id band extent pairs low high median negative base b c d'.split());print(o.round(2).to_string(index=False))
 save('brick_shift_limits',o)
 s=json.loads(Path('assets/check22').read_text());s.update(shifts=compact(o));pack('check22',s)
if __name__=='__main__':centers()
