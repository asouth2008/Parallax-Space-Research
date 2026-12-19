from skynodes import *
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
def group():
 rng=np.random.default_rng(20261212);N=30000;d=761+rng.normal(0,11,N);rv=-301+rng.normal(0,1,N)
 sun=solar+rng.normal(size=(N,3))*[1.2,4,.7]
 rows=[];samples=[]
 for n,vals in inputs.items():
  p,q,*errors=vals
  def draw(l,h):
   s=rng.normal(size=N);return s*np.where(s<0,l,h)
  m=p+draw(*errors[:2])+draw(*errors[4:6]);k=q+draw(*errors[2:4])+draw(*errors[6:])
  for h in [0,1]:
   for dist in [761,784]:
    x,v,r,vr,vt,low=state(float(dist),p,q,h)
    rows.append([n,dist,h,p,q,*x,*v,r,vr,vt,low,206264.806/1000*vt/299792.458])
   a=state(d,m,k,h,rv,sun)
   for key,y in zip(['distance','radial','transverse','minimum_mass'],a[2:]):
    samples.append([n,h,key,N,*np.percentile(y,[16,50,84])])
 table=pd.DataFrame(rows,columns='sample distance halo pmra pmdec x y z vx vy vz r radial transverse floor_mass transit_arcmin'.split())
 table['transit_arcmin']=table.transit_arcmin*1000/60
 errors=pd.DataFrame(samples,columns='sample halo quantity draws low median high'.split())
 print(table.round(3).to_string(index=False));print(errors[errors.quantity=='minimum_mass'])
 save('m31_inputs',table);save('m31_sensitivity',errors)
 diff=.00474047*761*np.linalg.norm(np.array(inputs['Full'][:2])-inputs['Giants'][:2]);print('Velocity gap',diff)
 pack('approach20',dict(states=compact(table,8),trials=compact(errors),gm=g,delta=diff))
if __name__=='__main__':group()
