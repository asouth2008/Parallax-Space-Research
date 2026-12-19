from glob12 import field,F
from skynodes import *
def predict(d,h,n):
 def xyz(k):return d[[k+l for l in 'xyz']].values*[-1,1,1]
 x=xyz('origin')*.001+[8.2,0,.0208];v=xyz('velocity')+[-11.1,252.25,7.25]
 x=np.vstack([x,x+xyz('delta')*.001]);v=np.vstack([v,v+xyz('relative')])
 yrs=d.years.values.copy()
 def step(dt):
  s=np.tile(dt,2)[:,None]*(F/1e6)
  v[:]+=field(x,h)*(.5*s);x[:]+=v*s;v[:]+=field(x,h)*(.5*s)
 def rel(y):return y[len(d):]-y[:len(d)]
 for i in range(n):step(yrs/n)
 for i in range(2):
  dv=rel(v);dx=rel(x)
  t=-(dx*dv).sum(1)/(dv*dv).sum(1)*1e6/F
  yrs+=t;step(t)
 return np.linalg.norm(rel(x),axis=1)*206264806,yrs
def solve():
 d=pd.read_csv(R/'flybys.csv');a,b=predict(d,1,64)
 o=d[['a','b']].copy();o['min_au']=a;o['shift_au']=a-d.au;o['shift_yr']=b-d.years
 for k,h in [('weak',.8),('strong',1.2)]:o[k]=predict(d,h,64)[0]-d.au
 o['step_au']=abs(predict(d,1,32)[0]-a)
 o['rv_span']=(d.high-d.low)*206264.806
 u=1.3271244e11/149597870.7/d.speed**2
 o['focus_1sun']=u-u**2/(np.hypot(u,d.au)+d.au)
 return o
if __name__=='__main__':
 o=solve();save('flyby_tides',o);pack('tides17',compact(o,7));print(o.abs().describe().round(6).to_string());print(o.loc[o.shift_au.abs().idxmax()]);print(o[o.a.isin([5449,4544,5537])].head());print(sum(o.rv_span>o.shift_au.abs()))
