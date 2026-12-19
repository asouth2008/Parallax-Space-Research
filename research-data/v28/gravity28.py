"""Extend the archived group20.py transformations and uncertainty draws to encounter tests."""
from limb28 import *
from astropy.coordinates import SkyCoord
from scipy.integrate import solve_ivp
from astropy.constants import G
import astropy.units as u
g=G.to_value(u.kpc*(u.km/u.s)**2/u.Msun)*1e12
A=np.deg2rad(10.68471);B=np.deg2rad(41.26875)
base=np.array([[np.cos(A)*np.cos(B),np.sin(A)*np.cos(B),np.sin(B)],[-np.sin(A),np.cos(A),0],[-np.cos(A)*np.sin(B),-np.sin(A)*np.sin(B),np.cos(B)]])
basis=SkyCoord(x=base[:,0],y=base[:,1],z=base[:,2],representation_type='cartesian',frame='icrs').galactic.cartesian.xyz.value.T
inputs={'Full':[19.,-68.,7.,2.,17.,2.,2.,1.,4.,5.],'Giants':[36.57,-24.93,2.15,2.15,2.29,2.29,0.,0.,0.,0.]}
solar=np.array([10.6,247.,7.6]);reflex=np.array([13.2,-1.7,-19.2])
def state(d,mu1,mu2,halo,rv=-301.,sun=solar):
 x=np.multiply.outer(d,basis[0])+[-8.2,0,0]
 v=np.stack([rv+np.zeros_like(d),.00474047*d*mu1,.00474047*d*mu2],axis=-1)@basis+sun+halo*reflex
 r=np.linalg.norm(x,axis=-1);speed=np.linalg.norm(v,axis=-1)
 vr=np.sum(v*x,axis=-1)/r;vt=np.linalg.norm(np.cross(x,v),axis=-1)/r
 return x,v,r,vr,vt,r*speed**2/(2*g)

def encounter(r,vr,vt,m):
 h=r*vt
 energy=(vr**2+vt**2)/2-g*m/r
 e=np.sqrt(1+2*energy*(h/(g*m))**2)
 return h**2/(g*m*(1+e))
def shells():
 c=db(sys.argv[1]);c.row_factory=sqlite3.Row
 records=[];track=[];spread=[]
 for row in c.execute("SELECT * FROM m31_inputs ORDER BY sample,halo,distance"):
  a=dict(row);r,vr,vt=a['r'],a['radial'],a['transverse']
  for m in [2,3,5]:
   p=encounter(r,vr,vt,m)
   def orbit(t,u):
    x=u[:3];return 1.022712165*np.r_[u[3:],-g*m*x/np.linalg.norm(x)**3]
   def close(t,u):return u[:3]@u[3:]
   close.terminal=True;close.direction=1
   def edge(t,u):return np.linalg.norm(u[:3])-300
   u=np.array([a[k] for k in ['x','y','z','vx','vy','vz']])
   sol=solve_ivp(orbit,[0,15],u,method='DOP853',rtol=1e-11,atol=1e-10,events=(close,edge),dense_output=True)
   err=abs(np.linalg.norm(sol.y[:3,-1])-p)
   assert sol.status==1 and err<1e-5
   year=sol.t[-1];ts=sol.t_events[1]
   z=dict(sample=a['sample'],halo=a['halo'],distance=a['distance'],mass=m,peri=p,time=year,cross300=ts[0] if len(ts) else None,error=err,bound=int(a['floor_mass']<m),floor=a['floor_mass'],speed=vt)
   records.append(z);track.append(dict(**z,path=sol.sol(np.linspace(0,year,101))[:3].T.round(4).tolist()))
 rng=np.random.default_rng(20261212);N=30000;d=761+rng.normal(0,11,N);rv=-301+rng.normal(0,1,N)
 sun=solar+rng.normal(size=(N,3))*[1.2,4,.7]
 for n,vals in inputs.items():
  p,q,*errors=vals
  def draw(l,h):
   s=rng.normal(size=N);return s*np.where(s<0,l,h)
  x=p+draw(*errors[:2])+draw(*errors[4:6]);y=q+draw(*errors[2:4])+draw(*errors[6:])
  for halo in [0,1]:
   _,_,r,vr,vt,m0=state(d,x,y,halo,rv,sun)
   ref=c.execute("select low,median,high from m31_sensitivity where quantity='minimum_mass' and sample=? and halo=?",(n,halo)).fetchone()
   assert np.allclose(np.percentile(m0,[16,50,84]),list(ref),rtol=1e-6)
   for m in [2,3,5]:
    p0=encounter(r,vr,vt,m);a,b,f=np.percentile(p0,[16,50,84])
    spread.append(dict(sample=n,halo=halo,mass=m,p16=a,p50=b,p84=f,under100=float(np.mean(p0<100)),under300=float(np.mean(p0<300)),bound=float(np.mean(m0<m))))
 table('gravity.csv',records);table('sensitivity.csv',spread);dump('groups.json',dict(tracks=track,spread=spread))
if __name__=='__main__':shells()
