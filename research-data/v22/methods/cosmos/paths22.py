from skynodes import *
from scipy.interpolate import CubicHermiteSpline
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,minimize_scalar
from astropy import units as u
D=Path('vault22')
c=299792.458;AU=149597870.7;pc=3.08567758149e13;year=31557600.;conv=year/pc
names={'-31':'Voyager 1','-32':'Voyager 2','-98':'New Horizons','-23':'Pioneer 10','-24':'Pioneer 11'}
def vector(k):
 lines=(D/('v'+k+'.txt')).read_text().split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
 a=np.array([[float(s.split(',')[i]) for i in [0,2,3,4,5,6,7]] for s in lines]);assert len(a)==373
 return CubicHermiteSpline(a[:,0],a[:,1:4],a[:,4:7]*86400)
def solve():
 e=vector('399');sun=vector('10');norm=lambda a:np.linalg.norm(a,axis=-1)
 T=Time('2026-01-01',scale='utc')+np.arange(730)*u.day;t=T.tdb.jd
 ob=np.radians(23.43929111);R0=np.array([[1.,0,0],[0,np.cos(ob),-np.sin(ob)],[0,np.sin(ob),np.cos(ob)]])
 tab=pd.read_csv(R/'near_motion.csv',dtype={'source_id':str});tab=tab[tab.accepted].drop_duplicates('source_id').reset_index(drop=True)
 sky=SkyCoord(tab.ra.values*u.deg,tab.dec.values*u.deg,distance=tab.d.values*u.pc,pm_ra_cosdec=tab.pmRA.values*u.mas/u.yr,pm_dec=tab.pmDec.values*u.mas/u.yr,radial_velocity=tab.radial_velocity.values*u.km/u.s)
 epoch=345;t0=t[epoch];print(T[epoch].isot)
 sv=sky.velocity.d_xyz.value.T;sp=sky.cartesian.xyz.value.T+sv*(Time(t0,format='jd',scale='tdb').jyear-tab.epoch.values[:,None])*conv
 paths=[];tests=[];vis=[];cross=[];angles=[]
 for k,n in names.items():
  f=vector(k)
  def lag(t,sign):
   a=t
   for _ in range(5):
    v=f(a)-e(t);s=norm(v)/c;a=t+sign*s/86400
   return s,v
  down,v=lag(t,-1);up=lag(t,1)[0];geo=norm(f(t)-e(t))/c;rel=(f(t)-sun(t))/AU
  a=pd.DataFrame(dict(name=n,utc=T.isot,down=down,up=up,geo=geo,au=norm(rel),x=rel[:,0],y=rel[:,1],z=rel[:,2]));paths.append(a)
  for sign,label in [(-1,'received'),(0,'geometric'),(1,'sent')]:
   y=[geo,up,down][sign]-86400
   for i in np.where(y[1:]*y[:-1]<0)[0]:
    root=brentq(lambda tt:lag(tt,sign)[0]-86400,t[i],t[i+1],xtol=1e-10)
    cross.append([n,label,Time(root,format='jd',scale='tdb').utc.isot])
  v0=R0@v[epoch];g=SkyCoord(x=v0[0],y=v0[1],z=v0[2],representation_type='cartesian',frame='icrs')
  angles.append([n,0,g.spherical.lon.deg,g.spherical.lat.deg,down[epoch],norm(v0)/pc,'probe',len(angles),g.galactic.l.deg,g.galactic.b.deg])
  r0=R0@rel[epoch];u0=R0@(f(t0,1)-sun(t0,1))/86400
  def rhs(t,y):return np.r_[y[3:],-1.32712440018e11*year**2/AU**3*y[:3]/norm(y[:3])**3]
  sol=solve_ivp(rhs,[0,100000],np.r_[r0,u0*year/AU],rtol=1e-11,atol=1e-11,dense_output=True,method='DOP853')
  assert sol.success
  end=sol.sol(100000);asym=end[3:]*AU/year
  vel=sv-asym;b=np.clip(-np.sum(sp*vel,axis=1)/(norm(vel)**2*conv),0,1e5)
  d=norm(sp+vel*b[:,None]*conv)
  ix=np.argsort(np.where((b>0)&(b<1e5),d,np.inf))[:12]
  for j in ix:
   r=tab.iloc[j];line=sp[j]
   def near(v):
    fun=lambda y:norm(line+v*y*conv-sol.sol(y)[:3]*AU/pc)
    a=minimize_scalar(fun,bounds=[0,1e5],method='bounded');return a.x,a.fun
   tm,sep=near(sv[j]);h=line/norm(line)*r.radial_velocity_error
   lo,hi=near(sv[j]+h)[1],near(sv[j]-h)[1]
   velj=sv[j]-u0;dt=np.clip(-np.dot(line-r0*AU/pc,velj)/(norm(velj)**2*conv),0,1e5);straight=norm(line-r0*AU/pc+velj*dt*conv)
   tests.append([n,r['name'],r.source_id,tm,sep,min(lo,hi,sep),max(lo,hi,sep),straight,norm(u0),norm(asym),*line,*sv[j],*asym,r.d])
  vis.append(dict(name=n,p=np.round(sol.sol(np.linspace(0,1e5,201))[:3].T*AU/pc,9).tolist()))
 a=pd.concat(paths);b=pd.DataFrame(tests,columns='craft star source_id years gap lo hi line now end x y z vx vy vz ux uy uz pc'.split()).sort_values('gap')
 z=pd.DataFrame(cross,columns='craft path utc'.split());print(z);print(b.groupby('craft').head(1).iloc[:,:10].to_string(index=False))
 save('probe_daily',a);save('probe_near',b);save('probe_times',z);save('probe_links',pd.DataFrame(angles,columns='name zone ra dec seconds pc source idx l b'.split()))
 pack('probes22',dict(paths=vis,days=compact(a[['down','geo','up','au']],3),near=compact(b.drop(columns=['source_id']),8),times=compact(z),n=len(tab)))
if __name__=='__main__':solve()
