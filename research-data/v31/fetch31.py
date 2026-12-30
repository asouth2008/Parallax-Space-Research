"""Archive queries. DEC 29 UTC snapshot."""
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
 if x is None:q['params']['filters'].append(dict(paramName='t_obs_release',values=[dict(min=61393,max=61404)]))
 else:q['service']+='.Position';q['params']['position']=f'{x}, {y}, 0.0002'
 return tag+'.json',mast,['--data-urlencode','request='+json.dumps(q)]

def survey():
 yield jw('webb')
 for n,x,y in [('m51',202.469,47.195),('north',202.4617667,47.2107861),('ribbon',350.25,58.2011111),('clockwebb',136.35380362,-70.06509319)]:yield jw(n,x,y)
 yield roman('roman',[{'exposure_start_time':'>=2026-12-19'},{'exposure_start_time':'<2026-12-31'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI09'}])
 yield roman('clock',[],['136.35380362 -70.06509319'])
 yield roman('loc',[],['202.469 47.195','202.4617667 47.2107861','350.25 58.2011111','266.532881 -28.703762','266.534282 -28.702446','266.83580 -28.37667','55.566163 -47.218395','264.343789 73.128312','83.80565 -5.34855'])
 yield 'co.fits.gz','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/paws-pdbi+30m-12co10-1as-mom0.fits.gz'
 yield 'paws.html','https://www.iram.fr/ILPA/LP003/'
 yield 'padave.pdf','https://arxiv.org/pdf/2608.16802'
if __name__=='__main__':
 with ThreadPoolExecutor(6) as e:list(e.map(lambda a:get(*a),survey()))
