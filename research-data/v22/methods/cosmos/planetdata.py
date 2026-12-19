import pandas as pd, numpy as np,json,base64,re
from pathlib import Path
from astropy.coordinates import SkyCoord
from mapdata import read
def save(k,d):d.to_csv('records/'+k+'.csv',index=False)
def embed(k,d):Path('assets/'+k).write_text(d.to_json(orient='split',index=False,double_precision=8))
d=pd.read_csv('planets/systems.csv')
l=pd.read_csv('planets/pslabels.csv')
assert set(d.pl_name)==set(l.pl_name)
d=d.merge(l.drop(columns='pl_orbsmaxerr1'),on='pl_name',validate='1:1')
for k in ['pl_orbper','pl_orbsmax','pl_rade','pl_bmasse']:
 d[k+'_calc']=d[k+'_reflink'].str.contains('CALCULATED_VALUE',na=False).astype(int)
d['light_s']=d.pl_orbsmax*499.004783836
d['kepler_au']=(d.st_mass*(d.pl_orbper/365.25)**2)**(1/3)
d['gravity_earth']=d.pl_bmasse/d.pl_rade**2
d.loc[(d.pl_bmassprov!='Mass')|(d.pl_radelim!=0)|(d.pl_bmasselim!=0)|(d.pl_rade_calc==1),'gravity_earth']=np.nan
save('planets',d)
assert d.groupby('hostname')[['ra','dec','sy_dist','gaia_dr3_id']].nunique().max().max()==1
h=d.groupby('hostname').agg(ra=('ra','first'),dec=('dec','first'),pc=('sy_dist','first'),gaia=('gaia_dr3_id','first'),number=('pl_name','size'),flag=('pl_controv_flag','sum')).reset_index().rename(columns={'hostname':'name'})
q=SkyCoord(h.ra,h.dec,unit='deg').galactic;h['l']=q.l.deg;h['b']=q.b.deg;h['d']=h.pc/1000
c=read('cns');c['gaia']=c.GaiaDR3.astype(str).str.strip();c=c[c.gaia.str.fullmatch('[0-9]{12,}')&~c.gaia.duplicated(False)]
g=h.gaia.str.replace('Gaia DR3 ','',regex=False);h['cns']=g.where(~g.duplicated(False)).map(c.set_index('gaia').CNS5.astype(str).str.strip())
near=pd.read_csv('records/near.csv',dtype={'id':str});near['host']=near.id.map(h.dropna(subset='cns').set_index('cns').name)
save('near',near);save('hosts',h)
a=json.loads(Path('assets/near').read_text());names=near.set_index('id').host.dropna().to_dict()
if 'host' not in a['columns']:a['columns'].append('host')
for row in a['data']:row[len(a['columns'])-1:]=[names.get(str(row[13]))]
Path('assets/near').write_text(json.dumps(a,separators=(',',':')))
embed('hosts',h.dropna(subset=['d']).drop(columns=['gaia','cns','pc']))
fields='pl_name hostname sy_dist discoverymethod disc_year pl_orbper pl_orbsmax pl_orbeccen pl_rade pl_bmasse pl_bmassprov pl_eqt pl_insol st_teff st_mass pl_controv_flag pl_orbperlim pl_orbsmaxlim pl_radelim pl_bmasselim pl_orbper_calc pl_orbsmax_calc pl_rade_calc gravity_earth kepler_au'.split()
embed('planets',d[fields].sort_values(['hostname','pl_orbsmax','pl_orbper']))
print(len(h),h.d.count(),h.cns.count(),len(names),near.host.head(),d.gravity_earth.count(),d.pl_controv_flag.sum(),d.pl_orbperlim.value_counts())
t=d[d.hostname=='TRAPPIST-1'].sort_values('pl_name').reset_index()
out=[]
for i,(p,q) in enumerate([(2,3),(1,2),(2,3),(1,2),(1,1)]):
 x,y,z=t.pl_orbper[i:i+3];estimate=q/((p+q)/y-p/x)
 out.append([*t.pl_name[i:i+3],p,q,x,y,z,estimate,1440*(estimate-z)])
print(out[-1])
save('resonances',pd.DataFrame(out,columns='inner middle outer p q inner_d middle_d observed_d estimated_d difference_min'.split()))
