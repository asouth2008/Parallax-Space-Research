"""Test identifiable motion, and project published knot vectors without assigning a depth."""
from planes28 import *
from scipy.ndimage import maximum_filter,minimum_filter
from astropy.time import Time
def pair(dp,dv):
 t=-dp@dv/(dv@dv)
 return t,np.linalg.norm(dp+t*dv)
def geometry(c):
 global xy,mu
 a=c.execute("select * from orion_geometry where id in ('10','11','12') order by id").fetchall()
 xy=np.array([r[2:4] for r in a]);xy=(xy-[83.80565,-5.34855])*[3600*np.cos(np.deg2rad(5.34855)),3600]
 mu=np.array([r[8:10] for r in a])/1000
 result=[];rng=np.random.default_rng(20261219)
 for i,j in [(0,1),(0,2),(1,2)]:
  dp=xy[i]-xy[j];dv=mu[i]-mu[j]
  t,m=pair(dp,dv)
  def stress(theta,vel,cent):
   ang=np.arctan2(*mu.T)+np.deg2rad(theta)*rng.uniform(-1,1,(10000,3))
   speed=np.linalg.norm(mu,axis=1)*(1+vel*rng.uniform(-1,1,ang.shape))
   u=np.stack([np.sin(ang)*speed,np.cos(ang)*speed],axis=-1)
   v=u[:,i]-u[:,j]
   p=dp+cent*(rng.uniform(-1,1,v.shape)-rng.uniform(-1,1,v.shape))
   T=-np.sum(p*v,axis=1)/np.sum(v*v,axis=1)
   return np.percentile(T+2013,[5,95]),np.percentile(np.linalg.norm(p+T[:,None]*v,axis=1),[5,95])
  yr,sep=stress(5,.1,.05);yr1,sep1=stress(.5,0,0)
  result.append(dict(pair=str(i+10)+'/'+str(j+10),year2013=t+2013,year2007=t+2007,miss=m,AU414=m*414,yr05=yr[0],yr95=yr[1],arc05=sep[0],arc95=sep[1],angle05=sep1[0],angle95=sep1[1]))
 print(result);table('closest.csv',result)
 visits=[];ref=None;rows=[]
 for k in ['ori','car']:
  for r in json.load(open('raw/'+k+'-JWST.json'))['data']:
   if r['calib_level']!=3:continue
   if not (Path('raw/'+r['obs_id']+'.meta').exists() or ('F162M' in r['filters'] and r['proposal_id']=='7782')):continue
   start,end,release=Time([r[e] for e in ('t_min','t_max','t_obs_release')],format='mjd').isot
   visits.append(dict(product=r['obs_id'],program=r['proposal_id'],filters=r['filters'],start=start,end=end,release=release,rights=r['dataRights']))
   if 'F162M' in r['filters']:
    y=Time((r['t_min']+r['t_max'])/2,format='mjd').decimalyear
    rows.append([y,r['obs_id']])
 rows.sort();ref=rows[0][0]
 table('visits.csv',sorted(visits,key=lambda x:x['product']))
 epochs=[]
 for y,ID in rows+[(2026.77,'Roman approximation'),(2036.,'trial')]:
  for model in ('vector','common','radial'):
   centers=xy+mu*(ref-2013)
   v=mu if model=='vector' else mu.mean(axis=0) if model=='common' else (centers-[(83.809791667-83.80565)*3584.3,(-5.37458333+5.34855)*3600])/1200
   p=centers+v*(y-ref)
   epochs.append(dict(obs=ID,year=y,model=model,sep11_12=np.linalg.norm(p[1]-p[2]),**{str(i+10)+ax:round(z,6) for i,pt in enumerate(p) for ax,z in zip('EN',pt)}))
 table('epochs.csv',epochs);print(epochs[3:6])
 stars=[]
 old=set(p[0] for p in c.execute('select source_id from orion_astrometry'))
 for r in read('orion'):
  try:
   if float(r['ruwe'])>=1.4 or float(r['parallax'])<10*float(r['parallax_error']):continue
   r['legacy']=int(r['source_id'] in old);stars.append(r)
  except ValueError:pass
 stars.sort(key=lambda r:float(r['d']));table('anchors.csv',stars)
 print('Gaia',len(stars),sum(s['legacy'] for s in stars),np.round([float(s['d']) for s in stars]))
 return dict(xy=xy.tolist(),mu=mu.tolist(),closest=result,epochs=epochs,ref=ref,anchors=stars)
def plane(tag):return np.load('raw/'+tag+'.npy').astype(float)
def smooth(a,s):
 good=np.isfinite(a)
 return gaussian_filter(np.nan_to_num(a),s)/np.maximum(.001,gaussian_filter(good.astype(float),s))
def hp(a,s):return smooth(a,s)-smooth(a,14)
def offsets(j,r):
 # Compare the same valid pixels at all shifts. Positive offsets denote E and N.
 grid=np.arange(-12,13,2)
 coords=np.array(np.meshgrid(grid,grid)).reshape(2,-1).T
 def compare(x,y,rad):
  ix,iy=round(x),round(y);R=round(rad/.04)
  v,u=np.mgrid[-R:R+1:2,-R:R+1:2];use=u*u+v*v<=R**2
  u=u[use]+ix;v=v[use]+iy
  A=j[v,u];B=r[v[None,:]-coords[:,1,None],u[None,:]-coords[:,0,None]]
  m=np.isfinite(A)&np.all(np.isfinite(B),axis=0)
  if m.sum()<32:return
  a=A[m]-A[m].mean();b=B[:,m]-B[:,m].mean(axis=1)[:,None]
  sc=(b@a)/(np.linalg.norm(a)*np.linalg.norm(b,axis=1))
  if not np.all(np.isfinite(sc)):return
  i=np.argmax(sc)
  return [*coords[i]*.04,sc[i],sc[len(sc)//2],m.mean(),sc]
 return compare
def images(g):
 a=plane('oj162');b=plane('oj182')
 mask=(a>np.maximum(60,smooth(a,12)*1.8))&(maximum_filter(np.nan_to_num(a),size=41)==a)&(maximum_filter(np.nan_to_num(b),size=7)>90)
 yy,xx=np.where(mask);dist=np.hypot(xx-850,yy-850)
 ids=np.where((dist>170)&(dist<785))[0]
 print('possible compact peaks',len(ids))
 data=[];status=[];cuts={}
 for band in ['o1580','o1581','o2130','o2131']:
  r=plane(band);j0=a if '158' in band else plane('oj212')
  # Fit with a fixed reference mask only in star tests to permit migration of holes.
  j=hp(j0,2.65);k=hp(r,.9);k[~np.isfinite(r)]=np.nan
  compare=offsets(j,hp(r,.9));sel=[];pos=[]
  for ix in ids[np.argsort(-a[yy[ids],xx[ids]])]:
   x=xx[ix];y=yy[ix]
   if any(np.hypot(x-X,y-Y)<38 for X,Y in pos):continue
   if np.isfinite(r[y-4:y+5,x-4:x+5]).mean()<.9:continue
   m=compare(x,y,.65)
   if m is None or m[2]<.68 or max(abs(m[0]),abs(m[1]))>=.48:continue
   sel.append(m[:2]);pos.append((x,y))
   data.append(dict(band=band,target='peak',east=(850-x)*.04,north=(850-y)*.04,radius=.65,bestE=m[0],bestN=m[1],maxr=m[2],r0=m[3],valid=m[4],rcommon=None,rpred=None))
  reg=np.median(sel,axis=0) if sel else np.zeros(2)
  status.append([band,len(sel),*reg,*(np.std(sel,axis=0) if sel else [None,None])]);print(status[-1])
  compare=offsets(j,k)
  for i,(e,n) in enumerate(xy+mu*(g['ref']-2013)):
   for rad in [.65,1.15,1.6]:
    m=compare(850-e/.04,850-n/.04,rad)
    def corr(v):
     h=np.round((reg+v)/.08).astype(int)+6
     return m[-1].reshape(13,13)[h[1],h[0]] if m and np.all((h>=0)&(h<=12)) else None
    data.append(dict(band=band,target=str(i+10),east=e,north=n,radius=rad,bestE=m[0] if m else None,bestN=m[1] if m else None,maxr=m[2] if m else None,r0=m[3] if m else None,valid=m[4] if m else 0,rcommon=corr(mu.mean(axis=0)*4.03),rpred=corr(mu[i]*4.03)))
  cuts[band]=r[750:951:2,750:951:2].astype('f4')
 for name in ['oj162','oj182','oj212','oj470']:cuts[name]=plane(name)[750:951:2,750:951:2].astype('f4')
 np.savez_compressed(out/'knots.npz',**cuts)
 table('registration.csv',data);g['ties']=status;dump('knots.json',g)
if __name__=='__main__':
 g=geometry(db(sys.argv[1]));images(g)
