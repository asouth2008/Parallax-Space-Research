from pairsurvey import *
# Relative positions in AU. Relative velocity in AU/yr, angular accelerations in mas/yr^2.
i=4001;j=4000;d=near.loc[i].d
G=4*np.pi**2;ma=.394;mb=.176;mu=G*(ma+mb)
xy=offset(dr.loc[i],dr.loc[j]);sep=np.linalg.norm(xy);r=sep*d
row=ac.loc[i];acc=np.array([row.acceleration_ra,row.acceleration_dec]);av=np.linalg.norm(acc)
vxy=np.array([near.loc[j].pmRA-near.loc[i].pmRA,near.loc[j].pmDec-near.loc[i].pmDec])*d/1000
def inv(m,accel):
 R=(G*m*r/(accel*d*.001))**(1/3)
 z=np.sqrt(np.maximum(0,R**2-r**2))
 return R,z,np.sqrt(np.maximum(0,2*G*(ma+m)/R-vxy@vxy))*4.74047
R,z,limit=inv(mb,av)
# Update DR3 sky velocity by 1.5 years using the two-body acceleration inferred from A at DR4.
vxy=vxy-1.5*acc*d*.001*(ma+mb)/mb
R,z,limit=inv(mb,av)
print('R,z,limit,vxy',R,z,limit,vxy*4.74047,'projected',r,'av',av,'v0',np.linalg.norm(vxy)*4.74047)
print('HG',g[g.id==i][['east','north','EpochRAgaia','EpochDEgaia','EpochRAhip','EpochDEhip']].values)
print('gravity projection',R/d)
q=[]
for m in [.10,.15,.176,.20,.25]:
 for a0 in [av-.01,av,av+.01]:
  rr,zz,vlim=inv(m,a0)
  q.append(dict(mB=m,acc=a0,r_proj=r,r=rr,z=zz,vz_limit=vlim))
save('depth_sensitivity',pd.DataFrame(q))
print(pd.DataFrame(q).iloc[1::3].round(3))
# Positive z only. The (z,vz) and (-z,-vz) solutions share their projected history.
vz=np.linspace(-.99*limit,.99*limit,199)
x=np.tile([*list(xy*d),z],(len(vz),1));v=np.column_stack([np.tile(vxy,(len(vz),1)),vz/4.74047])
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
a=1/(2/R-np.sum(v*v,axis=1)/mu)
n=np.sqrt(mu/a**3)
C=1-R/a;S=np.sum(x*v,axis=1)/np.sqrt(mu*a)
peri=a*(1-np.hypot(C,S))
def advance(t):
 # Solve the change in eccentric anomaly, then use Lagrange f and g.
 dt=t-2017.5
 E=np.array([brentq(lambda e:e-c0*np.sin(e)+s0*(1-np.cos(e))-n0*dt,-12,12,xtol=1e-14) for c0,s0,n0 in zip(C,S,n)])
 q=1-np.cos(E);f=1-a/R*q;g0=dt-(E-np.sin(E))/n
 X=x*f[:,None]+v*g0[:,None]
 R2=np.linalg.norm(X,axis=1)
 fdot=-np.sqrt(mu*a)*np.sin(E)/R/R2;gdot=1-a/R2*q
 return X,x*fdot[:,None]+v*gdot[:,None]
def predict():
 u={k:advance(k) for k in [1991.4,1991.,2016.1,1992.,2000.,2016.,2026.,2036.,2050.]}
 for t,(xx,vv) in u.items():
  assert np.max(abs((.5*np.sum(vv*vv,axis=1)-mu/np.linalg.norm(xx,axis=1))+mu/(2*a)))<1e-10
  assert np.max(abs(np.cross(xx,vv)-np.cross(x,v)))<1e-9
 for idx in [0,50,99,149,198]:
  test=solve_ivp(lambda t,y:np.r_[y[3:],-mu*y[:3]/np.linalg.norm(y[:3])**3],(2017.5,2050),np.r_[x[idx],v[idx]],rtol=1e-11,atol=1e-12,method="DOP853")
  assert np.linalg.norm(test.y[:3,-1]-u[2050][0][idx])<1e-6
 def hg(t1,t2,k):
  x1,v1=u[t1];x2,v2=u[t2];return -(v2[:,k]-(x2[:,k]-x1[:,k])/(t2-t1))*mb/(ma+mb)*1000/d
 site=g[g.id==i].iloc[0];de=hg(site.EpochRAhip,site.EpochRAgaia,0);dn=hg(site.EpochDEhip,site.EpochDEgaia,1)
 f=pd.DataFrame(dict(peri=peri,z=z,vz=vz,hgE=de,hgN=dn,resid=np.hypot(de-site.east,dn-site.north)))
 for y in [1992,2000,2016,2026,2036,2050]:
  p=u[float(y)][0];f['rho'+str(y)]=np.linalg.norm(p[:,:2],axis=1)/d
  if y==2016:f['off16']=np.linalg.norm(p[:,:2]/d-offset(near.loc[i],near.loc[j]),axis=1)*1e3
 return f
f=predict()
print('peri',min(peri), '2050 range',f.rho2050.min(),f.rho2050.max(),'2036',f.rho2036.min(),f.rho2036.max())
print(f.iloc[[0,99,-1,f.resid.idxmin()]].round(4).to_string(index=False));save('depth_family',f)
pack('depth618',dict(proj=r,depth=z,acc=av,R=R,vlim=limit,xy=xy.tolist(),vxy=vxy.tolist(),family=compact(f)))
