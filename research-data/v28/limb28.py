"""Cross the optical direction with Jupiter. Reuse the v27 spectrum and one-minute tracks."""
from survey28 import *
import numpy as np, sqlite3
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar,brentq
from astropy.cosmology import Planck18
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import warnings
warnings.filterwarnings('ignore')
out=Path('out')
def dump(k,d):(out/k).write_text(json.dumps(d,allow_nan=False,default=float,separators=(',',':')))
def db(p):return sqlite3.connect(Path(p).resolve().as_uri()+'?mode=ro',uri=True)
def table(k,rows):
 with (out/k).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def read(n):return list(csv.DictReader(open('raw/'+n+'.csv')))
def mad(y):return 1.4826*np.median(abs(y-np.median(y)))
def spectrum():
 n,f,w,m,t=np.array(c.execute('select * from qso_pixels where mask=0 and ivar>0 order by nm').fetchall()).T
 a=read('qsoc')[0];source=a['source_id']
 assert '114356.35' in read('crf')[0]['dr14q_name']
 h=c.execute("select * from qso_reductions where rowid=1").fetchone()
 z0=c.execute("select z from jupiter_sightline limit 1").fetchone()[0]
 bins=[]
 for i in range(355,1030,2):
  sel=(n>=i)&(n<i+2)
  if sel.any():bins.append([i+1,round(np.average(f[sel],weights=w[sel]),3)])
 rng=np.random.default_rng(547);rows=[];models=[]
 for label,z in [('Sloan',z0),('Gaia QSOC',float(a['redshift_qsoc']))]:
  pred={}
  for tag,rest in [('Lyα',121.567),('Si IV blend',139.8),('C IV',154.94),('C III]',190.873),('Mg II',279.8)]:
   k=rest*(1+z);d=abs(n-k)/k*299792.458
   inside=d<2500;bg=(d>5500)&(d<9500)
   if inside.sum()<20 or bg.sum()<20:continue
   pred[tag]=round(k,3)
   b=np.median(f[bg])
   rows.append(dict(model=label,z=z,feature=tag,nm=round(k,4),n=int(inside.sum()),flux=round(np.mean(f[inside]),4),local=round(b,4),difference=round(np.mean(f[inside])-b,4),formal=round(np.sqrt(np.sum(1/w[inside]))/inside.sum(),4)))
  models.append(dict(label=label,z=z,edge=round(91.176*(1+z),2),lines=pred,pc=Planck18.comoving_distance(z).value*1e6,look=Planck18.lookback_time(z).value,age=Planck18.age(z).value,da=Planck18.angular_diameter_distance(z).value))
 def contrast(l,r):
  def blocks(x):
   return np.array([np.median(f[(n>=u)&(n<u+3)]) for u in range(x,x+21,3)])
  a,b=blocks(l),blocks(r)
  def res(x):return np.median(rng.choice(x,(5000,len(x))),axis=1)
  return [l,r,round(np.median(a)/np.median(b),4),*np.percentile(res(a)/res(b),[16,84]).round(4)]
 result=dict(models=models,ratios=[contrast(377,418),contrast(371,424),contrast(567,592)],spectrum=bins,flags=int(a['flags_qsoc']),gaiaid=source)
 print(rows);print('models',models,'ratios',result['ratios'])
 table('lines.csv',rows);return result
def proj(a,b):
 ra,dec=np.deg2rad([a,b]);p=np.deg2rad(268.056595);q=np.deg2rad(64.495303)
 B=np.arcsin(-(np.sin(q)*np.sin(dec)+np.cos(q)*np.cos(dec)*np.cos(p-ra)))
 pa=np.arctan2(np.cos(q)*np.sin(p-ra),np.sin(q)*np.cos(dec)-np.cos(q)*np.sin(dec)*np.cos(p-ra))
 return pa,B
def skypos():
 a=read('qso')
 q=next(t for t in a if t['source_id']==read('qsoc')[0]['source_id'])
 s=next(t for t in a if t is not q)
 def pos(x):return np.array([float(x['ra']),float(x['dec'])])
 v=pos(s)+11.93*np.array([float(s['pmra'])/np.cos(np.deg2rad(float(s['dec']))),float(s['pmdec'])])/3.6e6
 return pos(q),v,s
def limb():
 q,star,s=skypos();origin=np.array(c.execute("select ra,dec from jupiter_sightline limit 1").fetchone())
 scale=[3600*np.cos(np.deg2rad(q[1])),3600]
 sd=(origin-q)*scale;cs=(star-q)*scale
 sites={};rows=[]
 for key,tag in [('earth','Geocenter'),('palma','LaPalma'),('green','Greenwich'),('denver','Denver')]:
  a=list(csv.reader(Path('raw',key+'.txt').read_text().split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()))
  col=lambda k:np.array([float(r[k]) for r in a])
  ra,dec=col(3),col(4)
  x,y=(np.column_stack([ra,dec])-q).T*np.array(scale)[:,None]
  pole,B=proj(ra,dec);angle=np.rad2deg(pole)%360
  eq=col(9)*.5;polar=eq*np.sqrt(np.sin(B)**2+(66854/71492)**2*np.cos(B)**2)
  alt=col(6) if key!='earth' else np.zeros_like(ra)
  ref=c.execute("select east,north from horizons_jupiter order by rowid").fetchall() if key=='earth' else c.execute("select east,north from jupiter_local where site=? order by minute",(tag,)).fetchall()
  assert len(ref)==len(a)==181
  err=np.hypot(*(np.column_stack([x,y])-sd-np.array(ref)).T)
  values=np.column_stack([x,y,eq,polar,angle,alt,col(16),col(18)])
  interp=CubicSpline(np.arange(181),values)
  def crossings(dx=0,dy=0,circular=False,km=0,twist=0):
   def func(t):
    u,v,r,b,p,*_=interp(t);u-=dx;v-=dy;p=np.deg2rad(p+twist)
    return np.hypot((u*np.cos(p)-v*np.sin(p))/(r*(1+km/71492)),(u*np.sin(p)+v*np.cos(p))/((r if circular else b)+r*km/71492))-1
   def sep(t):return np.hypot(*(interp(t)[:2]-[dx,dy]))
   t=minimize_scalar(sep,bounds=(0,180),method='bounded').x
   return [round(brentq(func,0,t),5) if func(t)<0 and func(0)>0 else None,round(t,5),round(brentq(func,t,180),5) if func(t)<0 and func(180)>0 else None,round(sep(t),5)]
  trials={};contacts=crossings()
  for kind,test in [('nominal',contacts),('old',crossings(*sd)),('sphere',crossings(circular=True)),('high',crossings(km=300)),('star',crossings(*cs)),('pole',crossings(twist=.5)),('east',crossings(.1,0)),('north',crossings(0,.1))]:
   trials[kind]=test
   rows.append(dict(site=key,model=kind,ingress=test[0],closest=test[1],egress=test[2],separation=test[3],altIn=round(interp(test[0])[5],3) if test[0] and key!='earth' else None,altOut=round(interp(test[2])[5],3) if test[2] and key!='earth' else None))
  print(key,'old track disagreement',err.max(),'pole offset',np.median(angle-col(12)),trials)
  sites[key]=dict(trials=trials,track=values.round(7).tolist(),resid=round(err.max(),6),poleDiff=round(np.median(angle-col(12)),4))
 table('contacts.csv',rows)
 return dict(ra=q[0],dec=q[1],old=sd.tolist(),control=cs.tolist(),star=s,sites=sites)
def optic():
 q,star,s=skypos()
 records=[];arrays={}
 for name in ['wide','wideg','wider','widei']:
  h=fits.open('raw/'+name+'.fits')[0];w=WCS(h.header,naxis=2)
  for band,pix in zip('grz' if name=='wide' else name[-1],h.data if name=='wide' else [h.data]):
   xy=np.array(w.world_to_pixel_values(*q));y,x=(np.indices((361,361))-180)*.23
   X,Y=w.world_to_pixel_values(q[0]-x/3600/np.cos(np.deg2rad(q[1])),q[1]-y/3600)
   v=map_coordinates(pix,[Y,X],order=1,cval=np.nan)
   code='LS' if name=='wide' else 'PS'
   arrays[code+band]=v
   for obj,center in [('QSO',q),('Star',np.array([float(s['ra']),float(s['dec'])]))]:
    x,y=map(float,w.world_to_pixel_values(*center));ij=np.arange(-30,31)
    ix,iy=map(round,[x,y]);patch=pix[iy-30:iy+31,ix-30:ix+31]
    scale=3600*w.proj_plane_pixel_scales()[0].value;distance=np.hypot(ij+ix-x,ij[:,None]+iy-y)*scale
    bg=patch[(distance>4)&(distance<6)];cs=patch-np.nanmedian(bg)
    for radius in [1.5,2.3]:
     m=distance<radius;wt=np.maximum(cs,0)*m;wt=np.nan_to_num(wt);wt/=wt.sum()
     u,v=w.pixel_to_world_values(ix+(wt*ij).sum(),iy+(wt*ij[:,None]).sum())
     dx,dy=(np.array([u,v])-center)*[3600*np.cos(np.deg2rad(center[1])),3600]
     records.append(dict(survey=code,band=band,object=obj,radius=radius,dx=round(dx,5),dy=round(dy,5),flux=round(float(np.nansum(cs[m])),5),sky=round(float(np.nanmedian(bg)),6),stack_mjd=h.header.get('MJD-OBS')))
 print('centroids',[(r['survey']+r['band'],r['object'],r['dx'],r['dy']) for r in records if r['radius']==2.3])
 table('optical.csv',records)
 np.savez_compressed('raw/optical.npz',**arrays)
if __name__=='__main__':
 c=db(sys.argv[1]);res=dict(**limb(),**spectrum());optic();dump('jovian.json',res)
