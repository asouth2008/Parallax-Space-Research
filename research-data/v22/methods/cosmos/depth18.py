from skynodes import *
import astropy.units as u
syr=31557600.;cau=499.004783836;pc=206264.806247
def read(k):return pd.read_csv(R/(k+'.csv'))
def rocks():
 b=read('minor_orbits')
 I,w,N=[np.radians(b[k].values) for k in ['i','w','om']]
 C=np.cos;S=np.sin
 a=b.a.values;e=b.e.values
 A=np.c_[C(N)*C(w)-S(N)*S(w)*C(I),S(N)*C(w)+C(N)*S(w)*C(I),S(w)*S(I)]
 B=np.c_[-C(N)*S(w)-S(N)*C(w)*C(I),-S(N)*S(w)+C(N)*C(w)*C(I),C(w)*S(I)]
 jd=Time('2026-12-12',scale='utc').tdb.jd
 s=read('sky_tracks').query('day==11 and body=="Sun"').iloc[0]
 sun=SkyCoord(s.ra,s.dec,unit='deg').cartesian.xyz.value*s.au
 d=0;eps=np.radians(23.4392911)
 for j in range(4):
  M=(np.radians(b.ma.values)+2*np.pi*(jd-b.epoch.values-d/86400)/b.per.values+np.pi)%(2*np.pi)-np.pi
  E=M.copy();E[e>.8]=np.sign(M[e>.8])*np.pi
  for i in range(18):E-=(E-e*S(E)-M)/(1-e*C(E))
  assert np.max(abs(E-e*S(E)-M))<1e-9
  x,y,z=((a*(C(E)-e))[:,None]*A+(a*np.sqrt(1-e*e)*S(E))[:,None]*B).T
  q=np.c_[x,y*C(eps)-z*S(eps),y*S(eps)+z*C(eps)]+sun
  d=np.linalg.norm(q,axis=1)*cau
  if j==0:q0=q.copy()
 ra=np.degrees(np.arctan2(q[:,1],q[:,0]))%360;dec=np.degrees(np.arctan2(q[:,2],np.hypot(*q[:,:2].T)))
 diff=np.degrees(np.arctan2(np.linalg.norm(np.cross(q,q0),axis=1),np.sum(q*q0,axis=1)))*3600
 return pd.DataFrame(dict(spkid=b.spkid,name=b.full_name,ra=ra,dec=dec,au=d/cau,lag_s=d,light_shift_arcsec=diff))
def build():
 b=rocks();save('rock_light',b)
 from anchor18 import check
 h=check(b);save('rock_checks',h)
 for j in h.itertuples():b.loc[b.spkid==j.spkid,['ra','dec','au','lag_s']]=[j.ra,j.dec,j.au,j.lag_s]
 t=read('tour');t=t[(t.name!='NGC 300 field')&(t.zone.isin([0,1,2,3,4,6]))].copy()
 rows=[]
 def add(name,zone,ra,dec,lag,d,src,idx):
  rows.append((str(name),zone,ra,dec,lag,d,src,int(idx)))
 for i,r in t.iterrows():add(r['name'],int(r.zone),r.ra,r.dec,r.light_yr*syr,r.pc,'tour',i)
 for i,r in b.iterrows():add(r['name'],0,r.ra,r.dec,r.lag_s,r.au/pc,'rock',r.spkid)
 for i,r in enumerate([('Kepler-66',293.9815378,46.687728,1202.96,2),('Kepler-67',294.1533505,46.1663976,1131.19,2),('Orion Bar',83.835312,-5.41957,390,2),('NGC 1317',50.684542,-37.103694,19110000,4),('NGC 300 field',13.774655,-37.692474,2080000,4)]):
  name,ra,dec,d,z=r;add(name,z,ra,dec,d*syr*3.261564,d,'field',i)
 for k,z,f,n in [('near',1,1,1000),('galactic',2,1000,1000),('group',3,1000,250),('volume',4,1e6,900),('web',5,1e6,1750),('deep',6,1e9,1400),('cosmos_depth',6,1e9,120)]:
  a=read(k)
  if k=='volume':a=a.rename(columns={'Dist':'d','Name':'name'})
  a=a[(a.d>0)&a.ra.notna()&a.dec.notna()&a.name.notna()];a=a.sample(n=min(n,len(a)),random_state=177)
  if k=='web':a['time']=cos.lookback_time(a.cz.values/299792.458).value
  for i,r in a.iterrows():
   if k=='near' and r.id in [3591,5449,919,4259]:continue
   if k=='group' and (np.hypot((r.ra-10.68458)*.75,r.dec-41.269)<.08 or np.hypot((r.ra-80.893)*.34,r.dec+69.756)<.15):continue
   d=r.d*f;lag=r.time*1e9 if z>=5 else d*3.261564
   add(r['name'],z,r.ra,r.dec,lag*syr,d,k,i)
 q=pd.DataFrame(rows,columns=['name','zone','ra','dec','seconds','pc','source','idx'])
 g=SkyCoord(q.ra,q.dec,unit='deg').galactic;q['l']=g.l.deg;q['b']=g.b.deg
 q=q.sort_values('seconds').reset_index(drop=True)
 assert np.isfinite(q[['seconds','pc','ra','dec','l','b']]).all().all()
 save('light_layers',q);print(len(q),q.groupby('source').size(),b.light_shift_arcsec.describe())
 q['lt']=np.log10(q.seconds);q['lp']=np.log10(q.pc)
 pack('depth18',dict(rows=compact(q.drop(columns=['seconds','pc']),7),anchors=compact(h.iloc[:,:8])))
if __name__=='__main__':build()
