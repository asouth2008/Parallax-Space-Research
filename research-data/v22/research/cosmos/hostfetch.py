from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
import requests,sys
def get(pair):
 k,url=pair
 try:
  r=requests.get(url,timeout=80);print(k,r.status_code,len(r.content),r.content[:48],flush=True)
  r.raise_for_status();Path('planets/'+k).write_bytes(r.content);Path('planets/'+k+'.url').write_text(url)
 except Exception as e:print(k,str(e)[:120],flush=True)
def many(d):
 with ThreadPoolExecutor(6) as t:list(t.map(get,d.items()))
def tap(s):return 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query='+quote(s,safe=',_*()').replace('%20','+')+'&format=csv'
def viz(t,ra,dec,r):return 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+t+'&-c='+str(ra)+'%20'+str(dec)+'&-c.rs='+str(r)+'&-out.max=1000&-out=**'
cols='pl_name,hostname,gaia_dr3_id,ra,dec,sy_dist,sy_disterr1,sy_disterr2,sy_pnum,discoverymethod,disc_year,disc_facility,pl_orbper,pl_orbpererr1,pl_orbpererr2,pl_orbsmax,pl_orbsmaxerr1,pl_orbsmaxerr2,pl_orbeccen,pl_rade,pl_bmasse,pl_bmassprov,pl_eqt,pl_insol,pl_orbincl,st_teff,st_rad,st_mass,st_lum,st_met,st_age,pl_tranmid,pl_trandep,pl_trandur,tran_flag,rv_flag,ima_flag,pl_controv_flag'
if __name__=='__main__':
 d={'systems.csv':tap('select '+cols+' from pscomppars'),'refHR.pdf':'https://arxiv.org/pdf/2503.13608','HR.jpg':'https://cdn.esawebb.org/archives/images/large/weic2504a.jpg','HRpage':'https://esawebb.org/images/weic2504a/','nasa':tap('select count(*) from pscomppars'),'ephems.csv':tap('select pl_name,pl_orbper,pl_orbsmax,pl_bmasse,pl_bmassprov,pl_rade,pl_orbeccen,sy_dist,st_mass,ra,dec,hostname from pscomppars where sy_dist < 100')}
 for i,(ra,dec) in enumerate([(80.45842053,-69.621251),(80.40939615,-69.607537)]):
  for k,tab in [('gaia','I/355/gaiadr3'),('smash','II/375'),('ogle','J/AcA/58/89'),('vmc','II/372'),('vhs','II/367/vhs_dr5'),('gaivar','I/358/vclassre')]:
   d[k+str(i)]=viz(tab,ra,dec,5)
 many(d)
