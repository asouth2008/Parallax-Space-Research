from pathlib import Path
import pandas as pd,numpy as np,base64,json,hashlib
from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree
from bs4 import BeautifulSoup
def save(k,d):d.to_csv('records/'+k+'.csv',index=False)
# Guard against spurious parallaxes. Retain the query as a QA sample.
a=pd.read_csv('motion/near4.csv',dtype={'source_id':str});flags=pd.read_csv('motion/nearflag.csv',dtype={'source_id':str})
assert len(a)==a.source_id.nunique()
a=a.merge(flags,on='source_id',how='left',validate='1:1')
n=pd.read_csv('records/near.csv',dtype={'id':str})
g=pd.read_csv('records/gaia_entries.csv',dtype={'cns':str})
dt=2017.5-n.epoch
ra=n.ra+n.pmRA.fillna(0)*dt/3.6e6/np.cos(n.dec*np.pi/180);dec=n.dec+n.pmDec.fillna(0)*dt/3.6e6
i,j,_=SkyCoord(a.ra,a.dec,unit='deg').match_to_catalog_sky(SkyCoord(ra,dec,unit='deg'))
a['nearest_cns']=n.id.values[i];a['sep_arcsec']=j.arcsec
a['pass_check']=(a.unreliable_astrometry==False)&(j.arcsec<1)&(abs(n.d.values[i]*a.parallax/1000-1)<.05)
b=a[a.pass_check];b=b[~b.duplicated('nearest_cns',keep=False)];print('Crosschecks',len(a),len(b),b.parallax.max(),a.unreliable_astrometry.value_counts().to_dict())
save('nearby_audit',a)
tags=g.dropna(subset=['cns']).groupby('cns').gaia_candidate_id.agg(list).to_dict()
star=b.set_index('nearest_cns').parallax.to_dict()
js=json.loads(Path('assets/near').read_text())
for name,obj in [('assoc',tags),('plx4',star)]:
 if name not in js['columns']:js['columns'].append(name)
 ix=js['columns'].index(name)
 for row in js['data']:row[ix:ix+1]=[obj.get(row[13])]
Path('assets/near').write_text(json.dumps(js,separators=(',',':')))
s=BeautifulSoup(Path('motion/physmoonpage').read_bytes(),'lxml')
u=[[z.get_text(' ',strip=True) for z in t.select('td')] for t in s.select('table')[1].select('tr')[1:]]
ref=pd.DataFrame([[v[0],float(v[1].split()[0]),v[-1]] for v in u],columns=['planet','reference_gm','source']);save('body_gm',ref)
sats=pd.read_csv('records/satellites.csv').query('primary_epoch')
summary=pd.read_csv('records/jpl_summary.csv').merge(sats[['code','planet','a_km']],on='code').merge(ref,on='planet')
summary['difference_percent']=100*(summary.inferred_gm/summary.reference_gm-1)
save('gravity_check',summary)
p=summary[summary.planet=='Jupiter'];print('Jupiter median',p.inferred_gm.median(),p.difference_percent.median())
a=SkyCoord(ra=83.633333333,dec=22.0144417,unit='deg').galactic
sn=pd.DataFrame([['Crab Nebula',83.633333333,22.0144417,6500/3261.56,a.l.deg,a.b.deg]],columns='name ra dec d l b'.split());save('remnants',sn)
js=json.loads(Path('assets/disc').read_text());js['data']=[v for v in js['data'] if v[0]!='Crab Nebula']+[[sn.iloc[0].get(k,None) for k in js['columns']]]
Path('assets/disc').write_text(json.dumps(js,separators=(',',':')))
for y in ('1999','2024'):
 if not Path('motion/view'+y+'.jpg').exists():continue
 Path('assets/plate'+y).write_text(json.dumps('data:image/jpeg;base64,'+base64.b64encode(Path('motion/view'+y+'.jpg').read_bytes()).decode()))
urls=[]
for p in sorted(Path('motion').glob('*.url')):
 f=p.with_suffix('')
 if not f.exists():continue
 urls.append([f.name,p.read_text(),f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest()])
if not Path('records/motion_sources.csv').exists():save('motion_sources',pd.DataFrame(urls,columns=['file','source_url','bytes','sha256']))
