"""Hold each star out of a robust model of pixel-phase-dependent photometry."""
from skynodes import *
def phase():
 b=pd.read_csv(R/'brick_native.csv').merge(pd.read_csv('vault22/positions.csv'),on=['visit','id']).merge(pd.read_csv(R/'brick_profile.csv')[['visit','id','fixed','free']],on=['visit','id'])
 q=pd.read_csv(R/'brick_stars.csv').set_index('id')
 out=[]
 for band,v in b[b.ok].groupby('band'):
  for h,late in [(10,False),(10,True),(11,True)]:
   a=v[(v.chip==h)&~v.late].merge(v[(v.chip==11)&(v.late==late)],on='id',suffixes=('','2'))
   xy=q.loc[a.id,['x','y']].values;xy=(xy-120)/120
   p=a[['x','y','x2','y2']].values*2*np.pi
   M=np.column_stack([np.ones(len(a)),xy,np.sin(p),np.cos(p)])
   prior=np.diag([0]+[2]*10)
   for method in ['small','large','tilt','wide','fixed','free']:
    y=np.log(a[method+'2'].values/a[method].values)
    ok=np.isfinite(y)
    for i in np.flatnonzero(ok):
     use=ok.copy();use[i]=False
     X=M[use];z=y[use];w=np.ones(len(z))
     for _ in range(6):
      beta=np.linalg.solve(X.T@(w[:,None]*X)+prior,X.T@(w*z))
      e=z-X@beta;mad=max(.001,1.4826*np.median(abs(e-np.median(e))))
      w=np.minimum(1.,1.5*mad/np.maximum(1e-10,abs(e)))
     res=y[i]-M[i]@beta
     out.append([a.id.iloc[i],band,h,late,method,len(z),100*np.expm1(y[i]-np.median(z)),100*np.expm1(res),100*mad])
 z=pd.DataFrame(out,columns='id band chip late method controls field corrected scatter'.split());save('brick_phase',z)
 t=z[z.id==24];print(t.groupby(['band','chip','late'])[['field','corrected','scatter']].agg(['min','max']).round(2).to_string())
 p=z[z.late].groupby('id').corrected.agg(['count','max','median']);p=p[p['count']==24].sort_values('max');print(p.head(),len(p))
 s=json.loads(Path('assets/check22').read_text());s.update(phase=compact(z[z.id.isin([24,68,22])]),nphase=len(p),rankphase=1+list(p.index).index(24));pack('check22',s)
if __name__=='__main__':phase()
