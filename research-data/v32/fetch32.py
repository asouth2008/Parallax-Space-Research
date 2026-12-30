"""Archive queries. DEC 30 UTC snapshot."""
"""Update the public-data snapshot from a clean directory."""
from pathlib import Path
import subprocess,json,csv,hashlib,sys
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def get(k,u,a=[],mx=180):
 p=Path('raw')/k
 if not p.exists():
  q=p.with_suffix(p.suffix+'.tmp')
  try:subprocess.run(['curl','-fsSL','--max-time',str(mx),*a,u,'-o',str(q)],check=True)
  except Exception as e:print('FAILED',k,str(e)[:110],flush=True);return
  q.rename(p)
 print(k,p.stat().st_size,flush=True)
 return p
mast='https://mast.stsci.edu/api/v0/invoke'

def viz(k,table):
 return k+'.tsv','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urlencode({'-source':table,'-out.all':'','-out.max':30000})
def roman(tag,conditions,pts=None):
 q=dict(conditions=conditions,limit=30000,select_cols="fileSetName filedate program program_title exposure_start_time optical_element detector ra dec calibration_software_version effective_exposure_time crds_context exposure_end_time productLevel exposure_type data_release_id".split(),skip_count=True)
 if pts:q.update(target=pts,radius=.1,radius_units='arcseconds')
 return tag+'.json','https://mast.stsci.edu/search/roman/api/v0.1/search',['-H','Content-Type: application/json','-d',json.dumps(q)]
def jw(tag,x=None,y=None):
 q=dict(service='Mast.Caom.Filtered',format='json',params=dict(columns='obsid,obs_id,proposal_id,target_name,filters,t_min,t_max,t_obs_release,s_ra,s_dec,t_exptime,calib_level,instrument_name,dataproduct_type,dataRights',filters=[dict(paramName=k,values=v) for k,v in dict(obs_collection=['JWST'],dataproduct_type=['image'],calib_level=[3]).items()]),pagesize=20000,page=1)
 if x is None:q['params']['filters'].append(dict(paramName='t_obs_release',values=[dict(min=61386,max=61405)]))
 else:q['service']+='.Position';q['params']['position']=f'{x}, {y}, 0.0002'
 return tag+'.json',mast,['--data-urlencode','request='+json.dumps(q)]

def sweep():
 yield jw('webb')
 yield jw('uds',34.3997,-5.195)
 yield jw('echo',350.25,58.201111111)
 yield jw('m51',202.469,47.195)
 yield roman('roman',[{'exposure_start_time':'>=2026-12-12'},{'exposure_start_time':'<2026-12-31'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI09'}])
 yield roman('clock',[],['136.35380362 -70.06509319'])
 yield roman('loc',[],['264.343789 73.128312','55.566163 -47.218395','34.3997 -5.195','202.469 47.195','202.4617667 47.2107861','350.25 58.201111111','266.532881 -28.703762','266.534282 -28.702446','266.8358 -28.37667'])
 for tag,table in [('grism','J/ApJS/225/27'),('skelton','J/ApJS/214/24'),('candels','J/ApJS/243/22')]:
  yield tag+'.tsv','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urlencode({'-source':table,'-c':'34.3997 -5.195','-c.rs':'35','-out.all':'','-out.max':5000})
 for tag,url in [('iram','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/'),('dja','https://dawn-cph.github.io/dja/spectroscopy/nirspec/'),('echoPDF','https://www.stsci.edu/jwst/phase2-public/8527.pdf'),('line','https://www.iram.fr/ILPA/LP003/'),('plot','https://arxiv.org/pdf/2608.16802')]:yield tag,url
def run(t):
 try:get(*t)
 except Exception as e:print(str(e)[:120])
if __name__=='__main__':
 with ThreadPoolExecutor(6)as e:list(e.map(run,sweep()))
