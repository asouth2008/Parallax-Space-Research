from skynodes import *
from scipy.ndimage import gaussian_filter
from scipy.stats import binned_statistic_2d
D=Path('vault22')
def profiles():
 b=pd.read_csv(R/'brick_stars.csv').set_index('id')
 f=np.load(D/'stamps.npz');t=pd.read_csv(D/'positions.csv').reset_index().merge(pd.read_csv(R/'brick_native.csv'),on=['visit','id']);out=[];cal=[]
 t=t[t.ok]
 for key,a in t.groupby('visit'):
  idx=a['index'].values;ids=a.id.values
  z=f['img'][idx].astype(float);z[f['dq'][idx]&3!=0]=np.nan
  Y,X=np.mgrid[-7:8,-7:8];x=X[None]+(a.x.round()-a.x).values[:,None,None];y=Y[None]+(a.y.round()-a.y).values[:,None,None]
  d=np.hypot(x,y);sky=(d>3)&(d<5.45);bg=np.nanmedian(np.where(sky,z,np.nan),axis=(1,2))
  norm=(z-bg[:,None,None])/a.large.values[:,None,None]
  for parity in [0,1]:
   ok=(ids%2!=parity)&(ids!=24)
   use=ok[:,None,None]&np.isfinite(norm);bins=np.arange(-4.625,4.75,.25)
   m=binned_statistic_2d(y[use],x[use],norm[use],statistic='median',bins=(bins,bins))[0]
   m=gaussian_filter(np.nan_to_num(m),.67)/np.maximum(.01,gaussian_filter(np.isfinite(m).astype(float),.67))
   model=lambda u,v:map_coordinates(m,[18+4*v,18+4*u],order=3,cval=0)
   for i in np.where(ids%2==parity)[0]:
    good=(d[i]<=3.45)&np.isfinite(z[i]);u,v,Z=x[i][good],y[i][good],z[i][good]
    A=np.array([model(u,v),np.ones_like(u),u,v,model(u-.05,v)-model(u+.05,v),model(u,v-.05)-model(u,v+.05)]).T
    vals=[]
    for k in [2,6]:
     M=A[:,:k];w=np.ones(len(Z))
     for _ in range(4):
      beta=np.linalg.lstsq(M*w[:,None],Z*w,rcond=None)[0];res=Z-M@beta
      w=np.minimum(1.,2.5*max(a.noise.iloc[i],1.4826*np.median(abs(res)))/np.maximum(abs(res),.01))
     vals.append(beta[0])
    out.append([key,ids[i],a.band.iloc[i],a.chip.iloc[i],a.late.iloc[i],*vals])
 o=pd.DataFrame(out,columns='visit id band chip late fixed free'.split());save('brick_profile',o)
 for k in [184,213]:
  p=o[o.band==k]
  for h,l in [(10,11),(10,2),(11,2)]:
   g=p[(p.chip==h)&~p.late].merge(p[p.late if l==2 else (p.chip==11)&~p.late],on='id',suffixes=('','2'))
   xy=b.loc[g.id,['x','y']].values;ii=g.index[g.id==24][0];nn=cKDTree(xy).query(xy[ii],k=61)[1][1:]
   for method in ['fixed','free']:
    u=-2.5*np.log10(g[method+'2'].values/g[method].values)
    for n in [15,30,60]:
     d=u[ii]-np.median(u[nn[:n]])
     cal.append([k,h,l==2,method,n,100*(10**(-.4*d)-1),1.4826*np.median(abs(u[nn[:n]]-np.median(u[nn[:n]])))])
 r=pd.DataFrame(cal,columns='band chip late model n change mad'.split());print(r[r.n==30].round(3).to_string(index=False));print(r.groupby(['band','late']).change.agg(['min','max']))
 save('brick_profile_checks',r)
 a=pd.read_csv(R/'brick_retest.csv');w=a[a.reliable].copy();w['weak']=w[['small','large','tilt','wide']].max(axis=1)
 vals=w.groupby('id').weak.agg(['count','max']);vals=vals[vals['count']==4].sort_values('max');print(vals.head(3));assert vals.index[0]==24
 obj=json.loads(Path('assets/check22').read_text());obj.update(profile=compact(r),rank=compact(vals.reset_index()));pack('check22',obj)
if __name__=='__main__':profiles()
