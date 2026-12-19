from skynodes import *
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import minimize_scalar
V=Path('vault20')
def lines(name):
 return (V/('sun'+name+'.txt')).read_text().split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
def solve():
 C=299792.458;au=149597870.7
 def vec(k):
  a=np.array([[float(r.split(',')[i]) for i in [0,2,3,4,5,6,7]] for r in lines(k)])
  return CubicHermiteSpline(a[:,0],a[:,1:4],a[:,4:7]*86400)
 E,J,S,I=map(vec,['399','599','10','501'])
 def emit(t):
  te=t
  for _ in range(5):
   d=np.linalg.norm(E(t)-J(te)-I(te),axis=-1);te=t-d/C/86400
  return te,d/C
 ts=Time('2026-01-01',scale='utc')+np.arange(365)*__import__('astropy.units',fromlist=['day']).day
 t=ts.tdb.jd;te,lag=emit(t)
 check=np.array([float(r.split(',')[5])*60 for r in lines('check')])
 h=E(t)-S(t);j=J(te)-S(t);io=I(te)
 df=pd.DataFrame(dict(utc=ts.isot,jd_rx=t,jd_tx=te,lag_s=lag,jpl_s=check,residual_ms=(lag-check)*1000,au=lag*C/au))
 for v,name,z in [(h,'earth',au),(j,'jupiter',au),(io,'io',1)]:
  for i,k in enumerate('xyz'):df[name+'_'+k]=v[:,i]/z
 # Approximate center of the shadow crossing. No corrections for limb, penumbra, finite motion of shadow or visibility.
 def norm(a):return np.linalg.norm(a,axis=-1)
 def offset(u):
  sun=J(u)-S(u);p=I(u);e=sun/norm(sun)[...,None];dist=(p*e).sum(axis=-1)
  return norm(p-dist[...,None]*e)+np.maximum(0,-dist)
 t0=Time('2026-01-01',scale='tdb').jd
 grid=t0+np.arange(-2,365*12+3)/12;z=offset(grid)
 rows=[]
 for i in np.where((z<130000)&(z<np.roll(z,1))&(z<np.roll(z,-1)))[0]:
  t=grid[i]+minimize_scalar(lambda x:offset(grid[i]+x),bounds=(-.09,.09),method='bounded',options={'xatol':1e-9}).x
  if offset(t)>69000 or not t0<=t<t0+365:continue
  tr=t
  for _ in range(5):delay=norm(E(tr)-J(t)-I(t))/C;tr=t+delay/86400
  rows.append([t,tr,Time(t,format='jd',scale='tdb').utc.isot,Time(tr,format='jd',scale='tdb').utc.isot,delay,offset(t)])
 events=pd.DataFrame(rows,columns='jd_emit jd_rx emit_utc rx_utc lag_s axis_km'.split());events['extra_s']=events.lag_s.diff()
 save('io_clock',df);save('io_shadow',events)
 print(df.iloc[[df.lag_s.idxmin(),df.lag_s.idxmax()]][['utc','lag_s','jpl_s','residual_ms']]);print(df.residual_ms.abs().max(),df.lag_s.max()-df.lag_s.min(),len(events),events.extra_s.min(),events.extra_s.max())
 pack('signal20',dict(days=compact(df,8),eclipses=compact(events,8)))
if __name__=='__main__':solve()
