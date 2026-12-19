from skynodes import *
import astropy.units as u
from itertools import product
conv=1.022712165e-6
def compute():
 t=pd.read_csv(R/'near_motion.csv',dtype={'source_id':str})
 t=t[t.accepted].copy().drop_duplicates('source_id').reset_index(drop=True)
 sc=SkyCoord(t.ra.values*u.deg,t.dec.values*u.deg,distance=t.d.values*u.pc,pm_ra_cosdec=t.pmRA.values*u.mas/u.yr,pm_dec=t.pmDec.values*u.mas/u.yr,radial_velocity=t.radial_velocity.values*u.km/u.s).galactic
 p=sc.cartesian.xyz.value.T;v=sc.velocity.d_xyz.value.T
 n=len(t);print(n,n*(n-1)//2,t.host.notna().sum(),flush=True)
 def approach(p,v):
  s=np.linalg.norm(v,axis=-1)
  dt=-(p*v).sum(axis=-1)/np.maximum(1e-20,s*s)
  return dt/conv,np.linalg.norm(p+dt[...,None]*v,axis=-1),s
 use=[]
 for i in range(n-1):
  time,d,s=approach(p[i+1:]-p[i],v[i+1:]-v[i])
  j=np.nonzero((abs(time)<=1e5)&(d<=1)&(s>=10))[0]+i+1
  if len(j):use.extend([(i,k) for k in j])
 i,j=np.asarray(use).T
 flip=t.host.notna().values[j]&t.host.isna().values[i];i,j=np.where(flip,j,i),np.where(flip,i,j)
 dp=p[j]-p[i];dv=v[j]-v[i];time,d,s=approach(dp,dv)
 velerr=p/np.linalg.norm(p,axis=1)[:,None]*t.radial_velocity_error.values[:,None]
 tests=np.array([approach(dp,dv+velerr[j]*b-velerr[i]*a)[:2] for a,b in product([-1,0,1],repeat=2)])
 out=pd.DataFrame(dict(a=t.id.values[i],b=t.id.values[j],now=np.linalg.norm(dp,axis=1),speed=s,years=time,pc=d,au=d*206264.806,low=tests[:,1].min(0),high=tests[:,1].max(0),early=tests[:,0].min(0),late=tests[:,0].max(0),host=t.host.values[i],other=t.host.values[j]))
 for key,vals in [('delta',dp),('relative',dv),('origin',p[i]),('velocity',v[i])]:
  for l,w in enumerate('xyz'):out[key+w]=vals[:,l]
 out=out.sort_values('pc').reset_index(drop=True)
 a=out.merge(t[['id','name']],left_on='a',right_on='id').merge(t[['id','name']],left_on='b',right_on='id')
 print(len(a),a.host.count(),a[a.host.notna()].iloc[:5][['name_x','name_y','host','speed','years','au','low','high']].to_string(index=False));print(a.iloc[:4][['name_x','name_y','speed','years','au','low','high']])
 return out
if __name__=='__main__':save('flybys',compute())
