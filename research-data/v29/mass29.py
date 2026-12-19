"""Predict a held-out HI field and satellite forces under competing potential models."""
from disk29 import *
def bary(r,n,D):
 # exponential stellar/gas disks and a Hernquist bulge. Units kpc and km/s.
 d=D/785
 def expo(M,R):
  y=r/(2*R*d)
  return 2*G*M*d/R*y*y*(iv(0,y)*kv(0,y)-iv(1,y)*kv(1,y))
 return n*(expo(7e10,5.7)+G*3e10*d*d*r/(r+.8*d)**2)+expo(8e9,10)
def halo(r,a,b,k):
 u=r/b
 if k=='NFW':return a*(np.log1p(u)-u/(1+u))
 return a*(u-np.arctan(u))
def model(db):
 rows=read('hi.csv');rho,vel,err=np.array([[float(r[x]) for r in rows] for x in ('kpc','v','err')])
 train=rho<22;valid=(rho>=22)&(rho<31)
 sat=db.execute('select key,name,ra,dec,distance,distance_em,distance_ep,vlos_systemic from m31_members where vlos_systemic is not null order by key').fetchall()
 outmodels=[];sats=[];curves=[];rnd=np.random.default_rng(118)
 dist={key:dist+rnd.normal(size=5000)*.5*(lo+hi) for key,_,_,_,dist,lo,hi,v in sat}
 for D in (761,784):
  x=rho*D/785
  for n in [.7,1.,1.3]:
   vb=bary(x,n,D)
   for typ in ['NFW','core']:
    def fit(m):
     sol=least_squares(lambda p:(np.sqrt(vb[m]+G*halo(x[m],*np.exp(p),typ)/x[m])-vel[m])/np.hypot(err[m],6),np.log([1e12,20]),bounds=(np.log([1e8,1.]),np.log([1e14,100.])))
     a,b=np.exp(sol.x);return a,b,np.sqrt(vb+G*halo(x,a,b,typ)/x)
    a0,b0,pre=fit(train);a,b,v=fit(train|valid)
    metric=lambda p:float(np.sqrt(np.mean((p[valid]-vel[valid])**2)))
    mo=dict(D=D,n=n,kind=typ,A=a,rscale=b,held=metric(pre),stars=metric(np.sqrt(vb)),resub=metric(v),scaleTrain=b0,trainA=a0)
    outmodels.append(mo)
    for i,r in enumerate(x):
     curves.append(dict(D=D,n=n,kind=typ,r=r,v=vel[i],err=err[i],normal=np.sqrt(vb[i]),train=pre[i],vfit=v[i],dark=halo(r,a,b,typ),fraction=1-vb[i]/v[i]**2))
    for key,name,ra,dec,d,lo,hi,vlos in sat:
     z,e,north=project(ra,dec)
     xyz=np.array([e*d,north*d,z*d-D]);r=np.linalg.norm(xyz)
     # Sphericalized baryonic mass for exterior, test-object estimates only.
     def mass(r):
      k=D/785
      def expo(R):
       y=r/(R*k);return 1-(1+y)*np.exp(-y)
      return k*k*(n*(7e10*expo(5.7)+3e10*(r/(r+.8*k))**2)+8e9*expo(10))+halo(r,a,b,typ)
     def field(r):return G*mass(r)/r**2*1.022712165
     draw=dist[key];rr=np.sqrt(draw*draw+D**2-2*draw*D*z)
     q=np.percentile(field(rr),[16,50,84])
     sats.append(dict(D=D,n=n,kind=typ,key=key,name=name,ra=ra,dec=dec,d=d,lo=lo,hi=hi,vlos=vlos,x=xyz[0],y=xyz[1],z=xyz[2],r=r,stretch=field(r-.5)-field(r+.5),compress=field(np.hypot(r,.5))/np.hypot(r,.5),m=mass(r),a=field(r),a16=q[0],a50=q[1],a84=q[2],gproj=field(r)*np.hypot(e,north)*D/r))
 tab('mass.csv',outmodels);tab('forces.csv',sats);tab('curves.csv',curves)
 print('fits',[(v['D'],v['n'],v['kind'],round(v['rscale'],2),round(v['held'],2),round(v['stars'],2)) for v in outmodels])
 print('forces',[(v['key'],v['kind'],*[round(v[k],2) for k in ['r','a','a16','a84']]) for v in sats if v['D']==761 and v['n']==1 and v['key'] in ('m_032','ngc_0205','andromeda_12','andromeda_06')])
 dump('gravity.json',dict(models=outmodels,curves=curves,sats=sats))
if __name__=='__main__':model(sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True))
