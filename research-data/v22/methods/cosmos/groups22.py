from skynodes import *
from scipy.ndimage import gaussian_filter
from scipy.stats import binned_statistic_2d
D=Path('vault22')
from brick21 import img
def groups(survey=False):
 P=pd.concat([pd.read_csv(D/'fine.csv'),pd.read_csv('vault21/peaks.csv')],ignore_index=True)
 if survey:
  P=pd.read_csv(R/'brick_survey_neighbors.csv')
  P=P.sort_values('ratio',ascending=False).groupby(['id','band']).head(4).copy()
  P['rank']=P.groupby(['id','band']).cumcount()+1
 else:save('brick_fine',P)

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
   ok=(ids%2!=parity)&(~np.isin(ids,[22,24,68]))
   use=ok[:,None,None]&np.isfinite(norm);bins=np.arange(-4.625,4.75,.25)
   m=binned_statistic_2d(y[use],x[use],norm[use],statistic='median',bins=(bins,bins))[0]
   m=gaussian_filter(np.nan_to_num(m),.67)/np.maximum(.01,gaussian_filter(np.isfinite(m).astype(float),.67))
   model=lambda u,v:map_coordinates(m,[18+4*v,18+4*u],order=3,cval=0)
   J=np.linalg.lstsq(np.c_[b.loc[ids,['x','y']].values,np.ones(len(a))],a[['x','y']].values,rcond=None)[0][:2]
   for i in np.where(ids%2==parity)[0]:
    h=P[(P.id==ids[i])&(P.band==(182 if a.band.iloc[i]==184 else 212))].sort_values('rank')
    offsets=-(h[['east','north']].values/.088)@J if ids[i] in [22,24,68] else np.zeros((1,2))
    use=(d[i]<4.7)&np.isfinite(z[i]);u,v,Z=x[i][use],y[i][use],z[i][use]
    B=[model(u-dx,v-dy) for dx,dy in offsets]
    for method in ['flat','slope','shift']:
     C=B+[np.ones_like(u)]
     if method!='flat':C+=[u,v]
     if method=='shift':C+=[model(u-.05,v)-model(u+.05,v),model(u,v-.05)-model(u,v+.05)]
     M=np.array(C).T;w=np.ones(len(Z))
     for _ in range(4):
      beta=np.linalg.lstsq(M*w[:,None],Z*w,rcond=None)[0];res=Z-M@beta
      w=np.minimum(1.,2.5*max(a.noise.iloc[i],1.4826*np.median(abs(res)))/np.maximum(abs(res),.01))
     out.append([ids[i],key,a.band.iloc[i],a.chip.iloc[i],a.late.iloc[i],method,beta[0],*list(beta[1:len(B)])+[np.nan]*(4-len(B)),np.median(abs(res)),np.linalg.cond(M)])
 o=pd.DataFrame(out,columns='id visit band chip late model flux b c d residual condition_number'.split())
 save('brick_components',o)
 for (band,method),p in o.groupby(['band','model']):
  for chip,late in [(10,False),(10,True),(11,True)]:
   g=p[(p.chip==chip)&~p.late].merge(p[(p.chip==11)&(p.late==late)],on='id',suffixes=('','2'))
   xy=b.loc[g.id,['x','y']].values
   for n in [22,24,68]:
    i=g.index[g.id==n][0];nn=cKDTree(xy).query(xy[i],k=31)[1][1:]
    u=np.log(g.flux2.values/g.flux.values)
    m=np.nanmedian(u[nn]);cal.append([n,band,chip,late,method,100*np.expm1(u[i]-m),100*1.4826*np.nanmedian(abs(u[nn]-m))])
 t=pd.DataFrame(cal,columns='id band chip late model change scatter'.split());save('brick_core',t)
 print(t.groupby(['id','band','chip','late']).change.agg(['min','max']).round(2))
 s=json.loads(Path('assets/check22').read_text());s.update(core=compact(t),fine={k:img(z) for k,z in np.load(D/'fine.npz').items()});pack('check22',s)
if __name__=='__main__':groups()
