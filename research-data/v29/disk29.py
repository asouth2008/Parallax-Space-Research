"""M31 at the emission epoch. East, north, away form a right-handed frame."""
import numpy as np,sqlite3,sys,json,csv,os,hashlib,subprocess,math
from pathlib import Path
from scipy.optimize import least_squares
from scipy.special import iv,kv
from astropy.coordinates import SkyCoord
out=Path('out');raw=Path('raw')
G=4.30091727003628e-6
def dump(p,x): (out/p).write_text(json.dumps(x,ensure_ascii=False,allow_nan=False,default=float,separators=(',',':')))
def tab(p,rows):
 with (out/p).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def read(p):return list(csv.DictReader(open(out/p)))
def extract():
 # Preserve the catalog handles and the quantities needed for replay.
 rows=[]
 for t in ['pn','sanders']:
  lines=[s.rstrip('\n') for s in open(raw/(t+'.tsv')) if not s.startswith('#') and s.strip()]
  names=lines[0].split('\t')
  for line in lines[3:]:
   v=[r.strip() for r in line.split('\t')];d=dict(zip(names,v))
   if t=='pn':
    if d['Note'] or d['Host']:continue
    key='PN'+v[0];vel=d['HV']
   else:
    if not v[0].startswith('HII'):continue
    key=v[0];vel=d['Vel']
   if not vel or len(d['RAJ2000'].split())!=3:continue
   h,m,s=map(float,d['RAJ2000'].split());b,l,g=map(float,d['DEJ2000'].split())
   ra=(h+m/60+s/3600)*15;dec=b+l/60+g/3600
   rows.append(dict(id=key,ra=round(ra,7),dec=round(dec,7),v=float(vel),ha=d.get('Ha','')))
 tab('tracers.csv',rows)
 r=[]
 for line in subprocess.check_output(['pdftotext','-f','10','-l','10','-layout',str(raw/'hi2.pdf'),'-']).decode().splitlines():
  try:vals=list(map(float,line.split()[:8]))
  except ValueError:continue
  if len(vals)==8 and 8<=vals[0]<=37:r.append(dict(zip(['kpc','inc','pa','xc','yc','dv','v','err'],vals)))
 assert len(r)==29,len(r)
 tab('hi.csv',r)
A,B=np.deg2rad([10.68471,41.26875]);c=np.cos;s=np.sin
base=np.array([[c(A)*c(B),s(A)*c(B),s(B)],[-s(A),c(A),0],[-c(A)*s(B),-s(A)*s(B),c(B)]])
T=SkyCoord(x=base[:,0],y=base[:,1],z=base[:,2],representation_type='cartesian',frame='icrs').galactic.cartesian.xyz.value.T
def project(ra,dec):
 a,b=np.deg2rad([ra,dec])
 return np.stack([c(a)*c(b),s(a)*c(b),s(b)],axis=-1)@base.T
def disk(e,n,P=37.7,I=77.9):
 p,i=np.deg2rad([P,I]);x=e*s(p)+n*c(p);y=-e*c(p)+n*s(p);r=np.hypot(x,y/c(i));return x,y,r,x/r*s(i)
def optical(db):
 q=read('tracers.csv');v=np.array([float(t['v']) for t in q]);ha=np.array([float(t['ha'] or np.nan) for t in q]);h=np.array([t['id'].startswith('HII') for t in q]);z,e,n=project(*[[float(t[k]) for t in q] for k in ['ra','dec']]).T
 e=e/z*785;n=n/z*785
 x,y,r,b=disk(e,n)
 hi=read('hi.csv');curve=np.interp(r,[float(t['kpc']) for t in hi],[float(t['v']) for t in hi])
 obs=v+301;rows=[];rng=np.random.default_rng(2901)
 for mask,name in [(h,'HII'),(~h,'PN')]:
  sel=mask&(r>=8.5)&(r<=25)&(abs(b)>.55)
  for low,high in [(8.5,25),(8.5,16),(16,25)]:
   good=sel&(r>=low)&(r<high);a=obs[good];p=b[good];ratio=a/p
   boot=np.median(rng.choice(ratio,(3000,len(ratio))),axis=1)
   pred=curve[good]*p;d=np.median(abs(a-pred));ctrl=np.median(abs(a+pred))
   rows.append(dict(tracer=name,lo=low,hi=high,n=len(a),ne=np.median(a[p>0]),sw=np.median(a[p<0]),positive=int((ratio>0).sum()),speed=np.median(ratio),p16=np.percentile(boot,16),p84=np.percentile(boot,84),MAE=d,reverse=ctrl))
   print(name,len(a),low,high,np.round(list(rows[-1].values())[4:],2))
  f=mask&(r>8.5)&(r<25)
  fit=least_squares(lambda z:v[f]-z[0]-z[1]*disk(e[f],n[f],z[2],77.9)[3],[-301,235,38],loss='soft_l1',f_scale=25)
  print('fit',name,f.sum(),fit.x)
 # Finite angle of each direction relative to the systemic motion.
 pcases=[]
 for key,D,mu,nu in db.execute("SELECT sample,distance,pmra,pmdec FROM m31_inputs WHERE halo=0 ORDER BY sample,distance"):
  f=project(*[[float(t[k]) for t in q] for k in ['ra','dec']])@np.array([-301,.00474047*D*mu,.00474047*D*nu])
  for mask,name in [(h,'HII'),(~h,'PN')]:
   keep=mask&(r>=8.5)&(r<25)&(abs(b)>.55)
   val=(v[keep]-f[keep])/b[keep]
   pcases.append(dict(sample=key,D=D,tracer=name,speed=np.median(val),correct=int((val>0).sum()),maximum=np.max(abs(f[keep]+301))))
 tab('perspective.csv',pcases)
 print('projected',pcases)
 tab('rotation29.csv',rows)
 a=(r>8.5)&(r<25)&h&np.isfinite(ha);dust=[]
 for side in [1,-1]:
  M=a&(y*side>0);dust.append([int(M.sum()),np.median(ha[M])/100])
 print('ha',dust)
 use=(r>5)&(r<30)
 pts=[[q[i]['id'],*np.round([e[i],n[i],obs[i],r[i],b[i],curve[i]*b[i]],4)] for i in np.flatnonzero(use)]
 from scipy.spatial.distance import cdist
 H=np.flatnonzero(h&(r>=8.5)&(r<25)&(abs(b)>.55))
 P=np.flatnonzero((~h)&(r>=8.5)&(r<25)&(abs(b)>.55))
 xy=np.c_[e,n]
 dist=cdist(xy[H],xy[P])
 pairs=[];seen=set()
 for k in np.argsort(dist.ravel()):
  a,j=np.unravel_index(k,dist.shape);i,l=H[a],P[j]
  if dist[a,j]>.75:break
  if i in seen or l in seen or b[i]*b[l]<0:continue
  seen.update([i,l]);pairs.append(dict(h=q[i]['id'],p=q[l]['id'],sep=dist[a,j],dv=obs[i]/b[i]-obs[l]/b[l],los=np.sign(b[i])*(obs[i]-obs[l])))
 tab('pairs.csv',pairs)
 d=np.array([t['dv'] for t in pairs]);boot=np.median(rng.choice(d,(3000,len(d))),1)
 mate=[len(d),np.median(d),*np.percentile(boot,[16,84]),np.median([t['los'] for t in pairs])]
 print('pairs',mate)
 return dict(points=pts,bulk=pcases,dust=dust,rows=rows,mate=mate)
def spin(P,I,sign):
 # pole components away,east,north. sign +1 for NW near, receding NE.
 p,i=np.deg2rad([P,I]);return np.array([-sign*c(i),c(p)*s(i),-s(p)*s(i)])@T
def orbit(db):
 models=[];stats=[]
 for a in db.execute("select * from m31_inputs order by sample,distance,halo"):
  key,D,halo,pmx,pmy=a[:5];x=np.array(a[5:8]);v=np.array(a[8:11])
  h=np.cross(x,v);h/=np.linalg.norm(h)
  for sign in (1,-1):
   L=spin(37.7,77.9,sign)
   models.append(dict(sample=key,D=D,halo=halo,near='NW' if sign==1 else 'SE',angle=np.degrees(np.arccos(L@h)),x=h[0],y=h[1],z=h[2],lx=L[0],ly=L[1],lz=L[2],vt=a[13]))
 rng=np.random.default_rng(20261212);N=30000;d=761+rng.normal(0,11,N);rv=-301+rng.normal(0,1,N)
 sun=[10.6,247.,7.6]+rng.normal(size=(N,3))*[1.2,4,.7]
 for n,vals in {'Full':[19.,-68.,7.,2.,17.,2.,2.,1.,4.,5.],'Giants':[36.57,-24.93,2.15,2.15,2.29,2.29,0.,0.,0.,0.]}.items():
  p,q,*errors=vals
  def draw(l,h):
   a=rng.normal(size=N);return a*np.where(a<0,l,h)
  u=p+draw(*errors[:2])+draw(*errors[4:6]);w=q+draw(*errors[2:4])+draw(*errors[6:])
  for halo in [0,1]:
   x=d[:,None]*T[0]+[-8.2,0,0];v=np.stack([rv,.00474047*d*u,.00474047*d*w],axis=-1)@T+sun+halo*np.array([13.2,-1.7,-19.2])
   h=np.cross(x,v);r=np.linalg.norm(h,axis=1);h=h/r[:,None]
   ref=db.execute("SELECT median FROM m31_sensitivity WHERE sample=? and halo=? and quantity='transverse'",(n,halo)).fetchone()[0]
   assert np.isclose(ref,np.median(r/np.linalg.norm(x,axis=1)))
   for sign in [1,-1]:
    ang=np.degrees(np.arccos(h@spin(37.7,77.9,sign)));z=np.percentile(ang,[16,50,84])
    stats.append(dict(sample=n,halo=halo,near='NW' if sign==1 else 'SE',lo=z[0],median=z[1],hi=z[2],obtuse=np.mean(ang>90)))
 print('poles',[(v['sample'],v['near'],round(v['angle'],1)) for v in models if v['D']==761 and not v['halo']]);print(stats[:1],stats[4:5])
 tab('poles.csv',models);tab('pole_draws.csv',stats);return models,stats
def run(db):
 if '--extract' in sys.argv:extract()
 o=optical(db);m,p=orbit(db);dump('disk.json',dict(**o,poles=m,spread=p))
if __name__=='__main__':run(sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True))
