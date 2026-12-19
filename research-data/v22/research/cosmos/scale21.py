from skynodes import *
from scipy.optimize import least_squares,minimize_scalar
from scipy.interpolate import CubicHermiteSpline
from scipy.integrate import quad
from astropy import units as u
from decimal import Decimal
D=Path('vault21')
AU=149597870.7
def pulses():
 p=D/'timing.txt'
 if not p.exists():
  keep=[];raw=(D/'atnf').read_text(errors='replace')
  for r in raw.split('@'):
   rows=[a for a in r.splitlines() if a.split() and a.split()[0] in ['PSRJ','PMRA','PMDEC','PX','RAJ','DECJ','F0','F1','PEPOCH','ASSOC','DM']]
   if any(s.startswith('PX ') for s in rows):keep.append('\n'.join(rows))
  p.write_text('\n@\n'.join(keep))
 rows=[]
 for r in p.read_text().split('@'):
  w={a.split()[0]:a.split()[1:] for a in r.splitlines() if a.split()}
  if not all(k in w for k in 'PX RAJ DECJ PMRA PMDEC F0 F1 PEPOCH'.split()):continue
  v=lambda k:float(w[k][0])
  if len(w['PX'])!=3:continue
  e=abs(float(w['PX'][1])*10**Decimal(w['PX'][0]).as_tuple().exponent)
  if not (e>0 and v('PX')>=5*e and v('F1')<0):continue
  c=SkyCoord(w['RAJ'][0],w['DECJ'][0],unit=(u.hourangle,u.deg))
  pm=np.hypot(v('PMRA'),v('PMDEC'));d=1/v('PX');speed=4.74047*pm*d;P=1/v('F0');pdot=-v('F1')*P**2;shk=P*speed**2/(d*3.08567758149e16*299792.458)
  rows.append([w['PSRJ'][0],c.ra.deg,c.dec.deg,c.galactic.l.deg,c.galactic.b.deg,v('PEPOCH'),v('PX'),e,d*1000,v('PMRA'),v('PMDEC'),speed,P*1e3,pdot*1e20,shk*1e20,100*shk/pdot,100*shk/pdot/(1+e*d),100*shk/pdot/(1-e*d),w['PX'][-1],w['F1'][-1],w['PMRA'][-1],w.get('ASSOC',[''])[0]])
 a=pd.DataFrame(rows,columns='name ra dec l b epoch px err pc pmra pmdec speed ms pdot shk pct low high pxref spinref muref assoc'.split()).sort_values('pc').reset_index(drop=True)
 print('pulsars',len(a),sum(a.pct>50));print(a[['name','pc','pct']].nlargest(5,'pct'));print(a[a.name=='J0437-4715'].to_string(index=False))
 save('pulsar_motion',a);pack('pulse21',compact(a.drop(columns='assoc'),7))
def ortho():
 from group20 import base
 a=pd.read_csv(R/'lvdb.csv');a=a[(a.anchor==1)&a.vlos_systemic.notna()].copy()
 c=SkyCoord(a.ra.values,a.dec.values,unit='deg');projection=c.cartesian.xyz.value.T@base.T
 m=pd.read_csv(R/'m31_inputs.csv');m=m[(m.distance==761)&(m.halo==0)]
 a=a[['key','name','d','ra','dec','vlos_systemic']].copy()
 a[['z','east','north']]=projection*a.d.values[:,None];a.z-=761
 for r in m.itertuples():
  v=np.r_[-301,.00474047*761*np.array([r.pmra,r.pmdec])]
  a[r.sample]=projection@v;a[r.sample+'Res']=a.vlos_systemic-a[r.sample]
 a['delta']=a.Full-a.Giants;a['swing']=abs(a.delta);a=a.sort_values('swing',ascending=False)
 x=a.FullRes.values;y=a.GiantsRes.values
 rng=np.random.default_rng(123);i=rng.integers(0,len(x),(30000,len(x)))
 rms=lambda a:np.sqrt((a*a).mean(axis=-1))
 diff=rms(x[i])-rms(y[i]);q=np.percentile(diff,[2.5,50,97.5])
 print('sat',len(a),rms(x),rms(y),q);print(a.head(3).round(2).to_string(index=False))
 save('perspective',a);pack('sat21',dict(rows=compact(a,5),rms=[rms(x),rms(y)],q=q.tolist()))
def bao():
 a=pd.read_csv(D/'mean.txt',sep=r'\s+',comment='#',names=['z','ratio','kind']);C=np.loadtxt(D/'cov.txt');L=np.linalg.cholesky(C)
 g,w=np.polynomial.legendre.leggauss(64);z=a.z.values
 def pred(z,om,F):
  inv=lambda x:1/np.sqrt(om*(1+x)**3+1-om)
  dm=F*z*.5*(inv((g[None,:]+1)*z[:,None]*.5)@w);dh=F*inv(z)
  return dm,dh,(z*dm*dm*dh)**(1/3)
 def rem(p):
  dm,dh,dv=pred(z,*p);model=np.select([a.kind.str.startswith('DM'),a.kind.str.startswith('DH')],[dm,dh],dv)
  return a.ratio.values-model
 f=least_squares(lambda p:np.linalg.solve(L,rem(p)),[.3,30],bounds=([.01,15],[.9,50]))
 sig=np.sqrt(np.diag(np.linalg.inv(f.jac.T@f.jac)))
 a['fit']=a.ratio-rem(f.x);a['err']=np.sqrt(C.diagonal());a['resid']=(a.ratio-a.fit)/a.err
 a['events']=[(abs(pd.read_csv(R/'des_duration.csv').z-t)<.025).sum() for t in a.z];print('BAO',f.x,sig,2*f.cost)
 save('acoustic',a);pack('bao21',dict(data=compact(a),om=f.x[0],F=f.x[1],err=sig.tolist(),chi=2*f.cost))
 for u1,v in zip(z,pred(z,*f.x)[0]):assert abs(quad(lambda x:f.x[1]/np.sqrt(f.x[0]*(1+x)**3+1-f.x[0]),0,u1)[0]-v)<1e-8
def lines(k):return (D/(k+'.txt')).read_text().split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
def visitors():
 names=['1I / ʻOumuamua','2I / Borisov','3I / ATLAS'];data=[];out=[];maprows=[]
 for h,year in enumerate(['2017','2019','2025']):
  node=str(h+1)+'I';pts=[];fs=[]
  for j in [node,'199','299','399','499','599']:
   k=year+j;a=np.array([[float(s.split(',')[i]) for i in [0,2,3,4,5,6,7]] for s in lines(k)])
   t=a[:,0];s=CubicHermiteSpline(t,a[:,1:4],a[:,4:]*86400);fs.append(s);pts.append(np.round(a[:,1:4]/AU,6).tolist())
  for j in range(6):
   vec=lambda x:fs[0](x)-(fs[j](x) if j else 0);dist=lambda x:np.linalg.norm(vec(x),axis=-1)/AU
   i=dist(t).argmin();assert 0<i<len(t)-1
   tt=t[i]+minimize_scalar(lambda y:dist(t[i]+y),bounds=(-2,2),method='bounded').x
   sp=np.linalg.norm(fs[0](tt,1)-(fs[j](tt,1) if j else 0))/86400
   ve=np.sqrt(2*1.32712440018e11/(dist(tt)*AU)) if not j else None
   out.append([node,['Sun','Mercury','Venus','Earth','Mars','Jupiter'][j],tt,Time(tt,format='jd',scale='tdb').isot,dist(tt),sp,ve,np.sqrt(sp**2-ve**2) if not j else None])
  data.append(dict(name=names[h],start=t[0],p=pts))
  w=lines('earth'+node)[0].split(',');ra,dec,au,rv,lt=map(float,w[3:8]);g=SkyCoord(ra,dec,unit='deg').galactic
  assert abs(au*AU/299792.458-lt*60)<.1
  maprows.append([names[h],0,ra,dec,lt*60,au/206264.806247,'visitor',h,g.l.deg,g.b.deg])
 a=pd.DataFrame(out,columns='object body jd tdb au relative escape excess'.split());print(a[a.body.isin(['Sun','Earth','Jupiter'])].round(4).to_string(index=False));save('visitor_passes',a);pack('visitor21',dict(paths=data,events=compact(a,7)))
 p=pd.read_csv(R/'pulsar_motion.csv')
 for r in p.itertuples():maprows.append([r.name,2,r.ra,r.dec,r.pc*1.02927125e8,r.pc,'pulsar',r.Index,r.l,r.b])
 g=SkyCoord(266.535,-28.705,unit='deg').galactic
 maprows.append(['The Brick',2,266.535,-28.705,8000*1.02927125e8,8000,'brick',0,g.l.deg,g.b.deg])
 u=pd.DataFrame(maprows,columns='name zone ra dec seconds pc source idx l b'.split());save('sky_links',u);pack('sky21',compact(u,10));print(len(u)+10580)
if __name__=='__main__':pulses();ortho();bao();visitors()
