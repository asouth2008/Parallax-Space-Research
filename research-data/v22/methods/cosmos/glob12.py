from skynodes import *
from bs4 import BeautifulSoup
from astropy import units as u, constants
import re
V=Path('vault12')
def dataset(name):
 return BeautifulSoup((V/(name+'.html')).read_text(),'html.parser').select_one('.table1').select('tr')[1:]
def basic(r):
 d=r.select('td')
 return d[0].a['href'].split('/')[-1].split('.')[0],[' '.join(x.get_text(' ',strip=True).replace('−','-').split()) for x in d]
def parse():
 rows=[];props={}
 for r in dataset('parameter'):
  k,s=basic(r)
  m=re.findall(r'[-+]?\d*\.?\d+',s[7])
  if len(m)<3: print('mass?',k,m,s[7]);continue
  def num(a):
   try:return float(s[a].split()[0])
   except:return None
  props[k]=dict(mass_msun=float(m[0])*10**int(m[-1]),half_light_pc=num(11),half_mass_pc=num(12),escape_kms=num(22),dispersion_kms=num(21),vrot_kms=num(25),p_rot=num(26),mass_cell=s[7])
 for r in dataset('orbits'):
  k,s=basic(r);a=dict(key=k,name=s[0],**props.get(k,{}))
  for col,v in zip('ra dec l b d r_gc rv pmra pmdec rho X Y Z U V W peri apo'.split(),s[1:]):
   val=v.split('±')
   try:
    a[col]=float(val[0])
    if len(val)>1:a[col+'_err']=float(val[1])
   except:print('skipped',k,col,val)
  rows.append(a)
 t=pd.DataFrame(rows)
 print(t.shape,t.isnull().sum()[t.isnull().sum()>0],t.name.iloc[-2:],flush=True);print(t.nlargest(4,'mass_msun')[['name','mass_msun']])
 t['speed']=np.linalg.norm(t[['U','V','W']],axis=1)
 t['Lz']=t.X*t.V-t.Y*t.U
 t['light_yr']=t.d*3261.563777
 t['ang_half_arcmin']=t.half_light_pc/t.d*3.43774677
 t['pm_arcsec_25yr']=np.hypot(t.pmra,t.pmdec)*.025
 t['r0_check']=t.X+t.d*np.cos(np.radians(t.b))*np.cos(np.radians(t.l))
 print(t.r0_check.describe())
 save('halo_objects',t);return t
G=constants.G.to_value(u.kpc*(u.km/u.s)**2/u.Msun)
F=(u.km/u.s).to(u.kpc/u.Myr)
# Returns (km/s)^2/kpc in the published cluster axes
def field(x,h,energy=False):
 a,b,z=x.T;r=np.sqrt(a*a+b*b+z*z);s=np.hypot(z,.28);v=np.sqrt(a*a+b*b+(3+s)**2)
 if energy:return -G*(5e9/(r+1)+1.71e9/(r+.07)+6.8e10/v+h*5.4e11*np.log1p(r/15.62)/r)
 disk=6.8e10/v**3
 g=5e9/(r*(r+1)**2)+1.71e9/(r*(r+.07)**2)+h*5.4e11*(np.log1p(r/15.62)-r/(15.62+r))/r**3
 return -G*np.stack([a*(g+disk),b*(g+disk),z*(g+disk*(3+s)/s)],axis=1)
def evolve(t,step):
 n=len(t);s=np.array([.8,1.,1.2]);h=np.repeat(s,n)
 start=np.tile(t[['X','Y','Z']].values,(3,1));vel=np.tile(t[['U','V','W']].values,(3,1))
 H0=field(start,h,True)+.5*(vel**2).sum(1)
 rmin=np.linalg.norm(start,axis=1);rmax=rmin.copy();err=np.zeros_like(rmin)
 tracks=[];cross=[];tn=[];tp=[]
 for sign in [-1,1]:
  dt=sign*F*step;x=start.copy();v=vel.copy()
  w=field(x,h)*(.5*dt);hist=[];first=np.full_like(h,np.nan)
  for j in range(1,int(300/step)+1):
   v+=w;new=x+dt*v;w=field(new,h)*(.5*dt);v+=w
   flips=np.where(x[:,2]*new[:,2]<0)[0]
   for i in flips:
    f=x[i,2]/(x[i,2]-new[i,2]);at=sign*(j-1+f)*step;pos=x[i]+f*(new[i]-x[i])
    if np.isnan(first[i]):first[i]=at
    cross.append([t.key.iloc[i%n],h[i],at,pos[0],pos[1],np.hypot(*pos[:2])])
   x=new;r=np.linalg.norm(x,axis=1);rmin=np.minimum(r,rmin);rmax=np.maximum(r,rmax)
   if j%int(2/step)==0:hist.append(x.copy())
   if j%10==0:
    err=np.maximum(err,abs((field(x,h,True)+.5*(v**2).sum(1)-H0)/H0))
  tracks.append(np.array(hist))
  if sign<0:tn=first
  else:tp=first
 xyz=np.concatenate([tracks[0][::-1],start[None],tracks[1]],axis=0).transpose(1,0,2)
 summary=pd.DataFrame(dict(key=list(t.key)*3,halo=h,rmin=rmin,rmax=rmax,prev=tn,next=tp,drift=err))
 return summary,pd.DataFrame(cross,columns=['key','halo','time_myr','x','y','R_kpc']),xyz
def run():
 t=parse()
 assert t.key.is_unique and np.isfinite(t[['X','Y','Z','U','V','W']]).all().all()
 sun=dict(key='sun',name='Sun · circular reference',X=8.2,Y=0,Z=0,U=0,V=np.sqrt(-8.2*field(np.array([[8.2,0,0]]),1)[0,0]),W=0)
 t=pd.concat([t,pd.DataFrame([sun])],ignore_index=True)
 coarse,_,A=evolve(t,.01);s,c,B=evolve(t,.005)
 s['step_miss_kpc']=np.max(np.linalg.norm(A-B,axis=2),axis=1)
 s['rmin_change']=abs(s.rmin-coarse.rmin)
 s['rmax_change']=abs(s.rmax-coarse.rmax)
 s['safe']=(s.drift<.0001)&(s.step_miss_kpc<.1)
 s['dt_myr']=.005
 # Recheck the central plunges separately with a much smaller time step.
 hard=t[t.key.isin(s.loc[~s.safe,'key'])].reset_index(drop=True)
 if len(hard):
  mask=s.key.isin(hard.key)
  co,_,aa=evolve(hard,.002);hi,cc,bb=evolve(hard,.001)
  hi['step_miss_kpc']=np.max(np.linalg.norm(aa-bb,axis=2),axis=1)
  hi['rmin_change']=abs(hi.rmin-co.rmin);hi['rmax_change']=abs(hi.rmax-co.rmax)
  hi['safe']=(hi.drift<.0001)&(hi.step_miss_kpc<.1);hi['dt_myr']=.001
  assert list(s.loc[mask,'key'])==list(hi.key)
  for col in hi.columns:s.loc[mask,col]=hi[col].values
  c=pd.concat([c[~c.key.isin(hard.key)],cc],ignore_index=True)
  B[mask.values]=bb
 save('halo_flights',s);save('halo_crossings',c)
 print(s.groupby('halo').safe.sum(),s.groupby('halo').drift.max(),flush=True)
 print(s[s.key.isin(['sun','ngc6341','ngc0104','ngc5139','pal5'])].round(6).to_string(index=False))
 g=t.merge(s.query('halo==1 and safe'),on='key')
 print('rmin / published',np.nanmedian(g.rmin/g.peri),'rmax / published',np.nanmedian(g.rmax/g.apo))
 print('uncertain',s.query('not safe').key.unique())
 # Per-object pages keep only the selected trajectory in memory
 pack('haloIndex',dict(items=compact(t,7),summaries=compact(s,7),cross=compact(c,5)))
 for i in range(0,len(t),12):
  pack('haloTracks%d'%(i//12),[np.rint(B[j::len(t)]*1000).astype(int).tolist() for j in range(i,min(i+12,len(t)))])
if __name__=='__main__':run()
