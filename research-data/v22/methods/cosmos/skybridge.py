from pathlib import Path
import pandas as pd,numpy as np,json
from astropy.coordinates import SkyCoord
from astropy.cosmology import Planck18 as ref
from astropy import units as u
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
def rows(q):return json.loads(q.to_json(orient='records',double_precision=8))
def save(k,q):q.to_csv('records/'+k+'.csv',index=False)
def put(k,q):Path('assets/'+k).write_text(json.dumps(q,separators=(',',':'),allow_nan=False))
def jpl(k):
 r=json.load(open('flash/'+k+'.api'));q=pd.DataFrame(r['data'],columns=r['fields'])
 for field in q:
  if field!='full_name':q[field]=q[field].astype(float if field!='spkid' else int)
  else:q[field]=q[field].str.strip()
 assert q.spkid.is_unique
 return q
belt=jpl('belt');outer=jpl('outer');small=jpl('small')
assert (belt.diameter>20).all() and (small.diameter>10).all() and (outer.a>25).all() and (outer.H<5).all()
assert set(small[small.diameter>20].spkid)==set(belt.spkid)
a=pd.concat([belt,outer],ignore_index=True).drop_duplicates('spkid').copy();a['outer']=a.spkid.isin(outer.spkid);a['in_diameter_sample']=a.spkid.isin(belt.spkid)
assert a.e.max()<1
print('Orbits',len(a),len(belt),len(outer),len(small))
save('minor_orbits',a);save('size_control',small)
jup=json.load(open('assets/elements'))[8][0]
tests=[]
for n,num,den in [('3:1',3,1),('5:2',5,2),('7:3',7,3),('2:1',2,1)]:
 pos=jup*(den/num)**(2/3)
 for d in [10,20,50]:
  sub=small[small.diameter>d];dx=sub.a-pos
  for h in [.01,.015,.02]:
   core=(abs(dx)<h).sum();left=((dx<=-h)&(dx>-3*h)).sum();right=((dx>=h)&(dx<3*h)).sum()
   tests.append(dict(ratio=n,center=pos,cut=d,half=h,inside=core,left=left,right=right,flank_mean=(left+right)/2))
q=pd.DataFrame(tests);save('kirkwood',q);print(q[q.half==.015].round(4).to_string(index=False))
put('belt',dict(orbits=json.loads(a.to_json(orient='split',index=False,double_precision=10)),controls=small[['a','diameter']].round(7).values.tolist(),tests=rows(q)))
# Candidate repeat observations under independent cut variations. Preserve the original event designations.
t=pd.read_csv('flash/SN.dat',sep=r'\s+',dtype={'CID':str});t['row_id']=np.arange(len(t))
sky=SkyCoord(t.RA,t.DEC,unit='deg');i,j,d,_=sky.search_around_sky(sky,10*u.arcsec)
def cluster(radius):
 ok=(d.arcsec<radius)&(abs(t.PKMJD.values[i]-t.PKMJD.values[j])<10)&(abs(t.zHEL.values[i]-t.zHEL.values[j])<.002)
 return connected_components(coo_matrix((np.ones(ok.sum()),(i[ok],j[ok])),shape=(len(t),len(t))),directed=False)
n,t['event']=cluster(2)
assert all(np.array_equal(t.event,cluster(r)[1]) for r in [.2,1,5,10])
print('event ids',n,t.CID.nunique(),len(t))
save('pantheon_rows',t)
s=t.drop_duplicates('event').reset_index(drop=True).copy()
g=t.groupby('event');s['aliases']=g.CID.apply(lambda q:' / '.join(q.unique()));s['n_obs']=g.size()
s['mu']=g.MU_SH0ES.median();s['scatter']=g.MU_SH0ES.max()-g.MU_SH0ES.min()
s['dL_mpc']=10**((s.mu-25)/5)
s['d']=ref.comoving_distance(s.zHD.values).value/1000;s['time']=ref.lookback_time(s.zHD.values).value
s['z']=s.zHD;s['name']='SN '+s.aliases;s['ra']=s.RA;s['dec']=s.DEC
p=SkyCoord(s.ra,s.dec,unit='deg');s['l']=p.galactic.l.deg;s['b']=p.galactic.b.deg
cat=pd.read_csv('records/web.csv');host=SkyCoord(cat.ra,cat.dec,unit='deg')
def match(coords):
 idx,ang,_=coords.match_to_catalog_sky(host)
 return idx,ang.arcsec,s.zHEL.values*299792.458-cat.cz.values[idx]
idx,angle,delta=match(p)
s['candidate']=cat.name.values[idx];s['arcsec']=angle;s['dv']=delta
s['credible']=(angle<40)&(abs(delta)<500)
print('matched',s.credible.sum())
results=[]
for off in [0,-2,2,-1,1,-.5,.5]:
 ix,a0,dv=match(p.directional_offset_by(90*u.deg,off*u.deg))
 for lim in [15,30,40,60,90]:
  for v in [250,500,1000]:
   ok=(a0<lim)&(abs(dv)<v)
   results.append([off,lim,v,ok.sum(),(pd.Series(ix[ok]).value_counts()>1).sum()])
r=pd.DataFrame(results,columns=['shift_deg','limit_arcsec','vmax','matches','multiple']);print(r.query('vmax==500 and (shift_deg==0 or limit_arcsec==40)'));save('pantheon_controls',r)
s['sibling']=None
for key,h in s[s.credible].groupby('candidate'):
 if len(h)>1:
  print(key,h.aliases.tolist())
  if len(h)==2:s.loc[h.index,'sibling']=h.event.values[::-1].astype(int)
s.loc[~s.credible,['candidate','arcsec','dv']]=[None,np.nan,np.nan]
q=s['event name aliases ra dec l b z zHEL d time mu dL_mpc scatter n_obs PKMJD IS_CALIBRATOR candidate arcsec dv sibling'.split()]
save('pantheon_events',q)
put('snia',dict(events=rows(q),obs=rows(t[['event','CID','IDSURVEY','MU_SH0ES','MU_SH0ES_ERR_DIAG','PKMJD','zHD','zHEL','CEPH_DIST']])))
