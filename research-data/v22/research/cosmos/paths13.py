from skynodes import *
from sources13 import V
from jplephem.spk import SPK
from astropy import units as u
from scipy.optimize import minimize_scalar
AU=u.au.to(u.km);light=299792.458;sec=86400.;pcau=u.pc.to(u.au)
kernel=V/'de440s.bsp';K=SPK.open(str(kernel))
def pos(k,T):
 if k in [301,399]:return (K[0,3].compute(T)+K[3,k].compute(T)).T
 if k in [1,2]:return (K[0,k].compute(T)+K[k,k*100+99].compute(T)).T
 return K[0,k].compute(T).T
def unit(a):return a/np.linalg.norm(a,axis=-1,keepdims=True)
def geoc(k,T):
 e=pos(399,T);b=pos(k,T)-e
 for i in range(3):b=pos(k,T-np.linalg.norm(b,axis=-1)/light/sec)-e
 return b
def angles(a):
 x,y,z=np.moveaxis(a,-1,0);return np.degrees(np.arctan2(y,x))%360,np.degrees(np.arctan2(z,np.hypot(x,y)))
def uv(a,d):
 a=np.radians(a);d=np.radians(d)
 return np.stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)],-1)
def atlas13():
 z=[]
 for key,scale in [('near',1),('disc',1000),('group',1000),('web',1e6),('deep',1e9)]:
  t=json.loads(Path('assets/'+key).read_text());q=pd.DataFrame(t['data'],columns=t['columns']);q['pc']=q.d*scale
  q['family']=key;z.append(q)
 h=pd.read_csv(R/'halo_objects.csv');h['pc']=h.d*1000;h['family']='halo'
 s=pd.read_csv(R/'cosmos_depth.csv');s['pc']=s.d*1e9;s['family']='cosmos';s['ra']=s.w_ra;s['dec']=s.w_dec
 z.extend([h,s,pd.DataFrame([dict(name='M74 · NGC 628',ra=24.173958,dec=15.783667,pc=9840000,family='phangs')])])
 return pd.concat([t[['name','family','ra','dec','pc']].assign(idx=t.index) for t in z],ignore_index=True),z[0]
start=Time('2026-12-01T00:00:00',scale='utc').tdb.jd
names={10:'Sun',301:'Moon',1:'Mercury',2:'Venus',4:'Mars',5:'Jupiter',6:'Saturn',7:'Uranus',8:'Neptune'}
def build():
 days=np.arange(397);ts=start+days
 e=pos(399,ts)/AU
 a,star=atlas13()
 print('project',len(a),a.isnull().sum(),flush=True)
 xyz=uv(a.ra.values,a.dec.values)
 vel=np.zeros_like(xyz);n=len(star)
 ra=star.ra.values;de=star.dec.values
 vel[:n]=(uv(ra+90,de*0)*star.pmRA.values[:,None]+uv(ra,de+90)*star.pmDec.values[:,None])/(1000*pcau)
 vel[:n]+=xyz[:n]*(star.rv.fillna(0).values*31557600/u.pc.to(u.km)/star.d.values)[:,None]
 epoch=np.zeros(len(a));epoch[:n]=star.epoch.fillna(2000)
 inv=np.zeros(len(a));inv[:n]=1/(star.d.values*pcau)
 def source(j,T):
  return unit(xyz[j]+vel[j]*np.expand_dims((2000+(T-2451545)/365.25-epoch[j]),-1)-pos(399,T)/AU*np.expand_dims(inv[j],-1))
 tree=cKDTree(source(np.arange(len(a)),start+198))
 rows=[];events=[]
 for k,name in names.items():
  vec=geoc(k,ts);ra,dec=angles(vec);dist=np.linalg.norm(vec,axis=1)
  rows.append(pd.DataFrame(dict(day=days,body=name,ra=ra,dec=dec,au=dist/AU,delay_s=dist/light,earth_x=e[:,0],earth_y=e[:,1],earth_z=e[:,2])))
  # Directional screenings. The inner planets can move over 1 deg/day. Moon requires finer steps.
  h=1/48 if k==301 else 1/8
  t=start+np.arange(0,396+h/2,h)
  w=unit(geoc(k,t));pairs=tree.query_ball_point(w,np.radians(.23 if k==301 else .25))
  p,q=np.array([(i,j) for i,c in enumerate(pairs) for j in c]).T
  sep=np.linalg.norm(w[p]-source(q,t[p]),axis=1)
  r=pd.DataFrame(dict(i=p,j=q,d=sep)).sort_values(['j','i'])
  r['g']=((r.j!=r.j.shift())|(r.i.diff()>1)).cumsum()
  r=r.loc[r.groupby('g').d.idxmin()].sort_values('d')
  # Refine every candidate local segment by batched interval contraction.
  j=r.j.values;i=r.i.values
  def ds(T):return np.linalg.norm(unit(geoc(k,T))-source(j,T),axis=1)
  la=np.maximum(start,t[i]-h);hi=np.minimum(ts[-1],t[i]+h)
  for _ in range(24):
   c=(hi-la)/3;x=la+c;y=hi-c;sel=ds(x)<ds(y);la=np.where(sel,la,x);hi=np.where(sel,y,hi)
  T=.5*(la+hi);b=geoc(k,T);sky=source(j,T);a1,d1=angles(b);a2,d2=angles(sky)
  z=a.iloc[j].copy();z['body']=name;z['day']=T-start;z['utc']=Time(T,format='jd',scale='tdb').utc.isot
  z['sep_arcsec']=2*np.arcsin(ds(T)/2)*pcau;z['body_ra']=a1;z['body_dec']=d1;z['source_ra']=a2;z['source_dec']=d2;z['au']=np.linalg.norm(b,axis=1)/AU
  z['sun_deg']=np.degrees(np.arccos(np.clip(np.sum(unit(b)*unit(geoc(10,T)),axis=1),-1,1)))
  z=z.sort_values('sep_arcsec');print(k,len(z),z[['name','utc','sep_arcsec','sun_deg']].iloc[0].to_dict(),flush=True)
  events.append(z[(z.sep_arcsec<=180)|(z.family=='near')|z.index.isin(z.head(3).index)])
 r=pd.concat(rows);z=pd.concat(events).sort_values('sep_arcsec').reset_index(drop=True)
 save('sky_tracks',r);save('sky_passages',z)
 save('track_source',pd.DataFrame([dict(url=Path(str(kernel)+'.url').read_text(),sha256=hashlib.file_digest(kernel.open('rb'),'sha256').hexdigest(),start_tdb=start)]))
 pack('passages13',dict(events=compact(z,9),earth=np.round(e,9).tolist(),daily=compact(r[['day','body','ra','dec','au','delay_s']],8)))
 print(z.groupby(['body','family']).size(),flush=True)
if __name__=='__main__':build()
