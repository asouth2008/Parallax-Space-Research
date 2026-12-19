from bs4 import BeautifulSoup
from pathlib import Path
import pandas as pd, numpy as np,json
def table(k,cols):
 t=BeautifulSoup(Path('motion/'+k).read_bytes(),'lxml').select('table')[0]
 return pd.DataFrame([[c.get_text(' ',strip=True) for c in r.select('td')] for r in t.select('tr') if r.select('td')],columns=cols.split())
s=table('moonpage','jpl_row planet moon code ephem frame epoch a_km ecc arg_deg mean_deg inc_deg node_deg days apsidal_yr nodal_yr pole_ra pole_dec tilt_deg citation')
p=table('physmoonpage','planet moon code GM GM_err GM_ref radius_km radius_err radius_ref density density_err density_ref')
for k in 'a_km ecc arg_deg mean_deg inc_deg node_deg days pole_ra pole_dec tilt_deg'.split():s[k]=pd.to_numeric(s[k])
print(s.groupby('planet').moon.nunique());print(s.days.min(),s.ecc.max(),s[s.inc_deg>90].shape,s.groupby('planet').days.min())
s=s.merge(p.drop(columns=['moon','planet']),on='code',how='left',validate='m:1')
s['primary_epoch']=~s.sort_values('epoch').duplicated('code',keep='last').reindex(s.index)
s['delay_s']=s.a_km/299792.458
s['inferred_GM']=4*np.pi**2*s.a_km**3/(s.days*86400)**2
g=pd.to_numeric(s.GM,errors='coerce');r=pd.to_numeric(s.radius_km,errors='coerce')
s['surface_mps2']=1000*g/r**2;s['escape_kms']=np.sqrt(2*g/r)
profiles=[
 ('Titan','N₂ · CH₄','A thick nitrogen atmosphere feeds a methane cycle. Liquid hydrocarbons collect in lakes and seas.','saturn/moons/titan/facts'),
 ('Enceladus','H₂O · salts','Jets eject water vapor and ice grains from a subsurface ocean through cracks near the south pole.','saturn/moons/enceladus'),
 ('Io','SO₂ · sulfur','Volcanic gases supply a tenuous atmosphere dominated by sulfur dioxide.','jupiter/jupiter-moons/io/facts'),
 ('Europa','H₂O · salts','The icy surface covers a probable salty ocean. The liquid layer is inferred from several lines of evidence.','jupiter/jupiter-moons/europa'),
 ('Ganymede','H₂O · O₂','Ice covers a world with a tenuous oxygen atmosphere and its own magnetic field.','jupiter/jupiter-moons/ganymede'),
 ('Ariel','H₂O · CO₂','Surface spectra reveal carbon dioxide and water ice.','uranus/moons/ariel'),
 ('Triton','N₂ · CH₄','Nitrogen dominates its thin atmosphere. Methane is a minor constituent.','neptune/moons/triton')]
t=pd.DataFrame(profiles,columns=['moon','species','evidence','url']);t.url='https://science.nasa.gov/'+t.url+'/'
s=s.merge(t,on='moon',how='left')
s.to_csv('records/satellites.csv',index=False)
s=s[s.primary_epoch].sort_values(['planet','a_km'])
assert len(s)==460
print(s[s.moon.isin(['Enceladus','Titan','Ganymede','Moon','Triton','Phobos'])][['moon','radius_km','surface_mps2','days','inferred_GM']])
print(s[s.moon.str.contains('[<>&]')].moon)
print(s.loc[s.planet=='Jupiter',['moon','days']].head(9))
Path('assets/moons').write_text(s.to_json(orient='records'))
