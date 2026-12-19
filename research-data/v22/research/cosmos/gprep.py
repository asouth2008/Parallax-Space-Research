import pandas as pd,numpy as np,json
from astropy.coordinates import SkyCoord
from pathlib import Path
def read(n):return pd.read_csv('motion/'+n+'.csv',dtype={'source_id':str,'dr3_source_id':str},low_memory=False)
def save(n,d):d.to_csv('records/'+n+'.csv',index=False)
g=read('dr4all');key='gaia_candidate_id'
cross=read('cross4');cross=cross[cross.probable_match];cross=cross[~cross.duplicated(key,False)].copy()
h=pd.read_csv('records/hosts.csv',dtype={'cns':str});h['dr3_source_id']=h.gaia.str.replace('Gaia DR3 ','',regex=False)
h=h[h.gaia.notna()&~h.gaia.duplicated(False)]
s=read('dr4stars').merge(read('quality4'),on=key,validate='1:1')
g=g.merge(s,on=[key,'source_id'],how='left',validate='1:1').merge(cross[['source_id',key,'dr3_source_id','angular_distance']],on=['source_id',key],how='left',validate='1:1').merge(h[['name','cns','dr3_source_id']].rename(columns={'name':'archive_host'}),on='dr3_source_id',how='left',validate='m:1')
from mapdata import read as base
c=base('cns');c['dr3']=c.GaiaDR3.astype(str).str.strip();c=c[c.dr3.str.fullmatch('[0-9]{12,}')&~c.dr3.duplicated(False)]
g['cns']=g.dr3_source_id.map(c.set_index('dr3').CNS5.astype(str).str.strip())
g['alias']=g.cns.map({'424':'GJ 65 A','240':'van Maanen 2'})
g['local']=g.cns.map(pd.read_csv('records/near.csv',dtype={'id':str}).set_index('id').name)
g['local']=g['alias'].fillna(g.local)
print('Nearby links',g.cns.nunique())
sol=[]
for f in ['nss_multiple_orbits','nss_two_body_orbit','nss_two_body_orbit_supp']:
 d=read(f)
 cols='gaia_candidate_id source_id solution_type flags ra dec parallax parallax_error period period_error eccentricity eccentricity_error inclination inclination_error semi_major_axis semi_major_axis_error significance'.split()
 d=d[cols];d['table_name']=f;sol.append(d)
a=pd.concat(sol,ignore_index=True)
a['listed']=np.array([v in str(t).split(';') for v,t in zip(a.solution_type,a[key].map(g.set_index(key).solution_type))])
save('gaia_orbits',a)
a=a[a.listed & (a.period>0)]
a=a.sort_values(by=['table_name','significance'],ascending=[True,False]);a['n_sol']=a.groupby(key).period.transform('size')
a=a.drop_duplicates(key)
g=g.merge(a[[key,'period','period_error','n_sol','eccentricity','semi_major_axis','inclination','solution_type']].rename(columns={'solution_type':'chosen_solution'}),on=key,how='left',validate='1:1')
g['pc']=(1000/g.parallax).where((g.parallax/g.parallax_error>=10)&(g.unreliable_astrometry!=True))
pos=SkyCoord(g.ra,g.dec,unit='deg').galactic;g['l']=pos.l.deg;g['b']=pos.b.deg;g['d']=g.pc/1000
print(g[[key,'archive_host','cns','period','pc']].count(),g.archive_host.nunique(),g[g.pc.notna()].source_id.nunique())
print(g.sort_values('pc')[[key,'known_system','archive_host','pc','period']].head(6))
print(g[g.archive_host=='HR 8799'][[key,'period','period_error','pc','semi_major_axis']].to_string(index=False))
save('gaia_entries',g)
assert len(g)==9595 and g[key].is_unique
sel=g[[key,'source_id','known_system','archive_host','local','cns','gaia_confirmed_id','solution_type','period','period_error','n_sol','eccentricity','semi_major_axis','inclination','d','ra','dec','l','b']].rename(columns={key:'name'})
print('unsafe',sel.astype(str).apply(lambda c:c.str.contains('[<>&]').sum()).sum())
Path('assets/g4').write_text(sel.to_json(orient='split',index=False,double_precision=7))
# One-star astrometric scale check. Gaia DR4 photocentre is distinct from relative planet separation.
r=g.set_index(key).loc['Gaia-ASOI-07947'];w=pd.read_csv('records/hr_extra.csv').query("planet=='f'").iloc[0];rho=np.hypot(w.east_mas,w.north_mas)
rows=[]
for M in [1.3243136,1.5,1.7]:
 for p in [r.period-r.period_error,r.period,r.period+r.period_error]:
  ax=(M*(p/365.25)**2)**(1/3);amp=ax*r.parallax
  rows.append([M,p,ax,amp,2*amp,rho,rho/r.parallax,rho/amp-1,r.semi_major_axis/r.parallax])
print(rows[4])
save('hr_inner',pd.DataFrame(rows,columns='assumed_total_solar period_d a_au circular_mas bound_limit_mas ami_projected_mas projected_AU minimum_e photocenter_AU'.split()))
