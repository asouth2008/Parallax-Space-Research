"""Archive queries. Jan 1 UTC snapshot."""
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
def jw(tag,x=None,y=None,mission="JWST",radius=.0002,key="t_obs_release"):
 q=dict(service='Mast.Caom.Filtered',format='json',params=dict(columns='obsid,obs_id,proposal_id,target_name,filters,t_min,t_max,t_obs_release,s_ra,s_dec,t_exptime,calib_level,instrument_name,dataproduct_type,dataRights',filters=[dict(paramName=k,values=v) for k,v in dict(obs_collection=[mission],dataproduct_type=['image'],calib_level=[3]).items()]),pagesize=20000,page=1)
 if x is None:q['params']['filters'].append(dict(paramName=key,values=[dict(min=61386,max=61406.023)]))
 else:q['service']+='.Position';q['params']['position']=f'{x}, {y}, {radius}'
 return tag+'.json',mast,['--data-urlencode','request='+json.dumps(q)]

def sweep():
 yield jw('webb');yield jw('taken',key='t_min')
 yield jw('cas',350.25,58.20111111)
 x,y=23.53193495,30.77457208
 for tag,mission in [('tri','JWST'),('hst','HST'),('hlsp','HLSP'),('cxo','CHANDRA')]:yield jw(tag,x,y,mission,.0046)
 yield jw('spiral',202.469,47.195)
 yield roman('roman',[{'exposure_start_time':'>=2026-12-12'},{'exposure_start_time':'<2027-01-02'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI09'}])
 yield roman('newfiles',[{'filedate':'>=2026-12-30'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI09'}])
 yield roman('clock',[],['136.35380362 -70.06509319'])
 yield roman('sites',[],['264.343789 73.128312','55.566163 -47.218395','34.3997 -5.195','202.469 47.195','202.4617667 47.2107861','350.25 58.201111111','266.532881 -28.703762','266.534282 -28.702446','266.8358 -28.37667','23.53193495 30.77457208'])
 for key,url in [('lg','https://www2.lowell.edu/users/massey/lgsurvey.html'),('lgs','https://www2.lowell.edu/users/massey/lgsurvey/'),('lg3','https://www2.lowell.edu/users/massey/Survey.html'),('archive','https://archive.stsci.edu/hlsps/phatter/'),('xmm','https://heasarc.gsfc.nasa.gov/W3Browse/xmm-newton/m33xmm.html'),('snr','https://arxiv.org/pdf/1002.1833'),('paw','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/')]:yield key,url
 for n,tab in [('long','J/ApJS/187/495'),('lee','J/ApJS/212/8'),('m33x','J/A+A/538/A49'),('xray','J/A+A/426/11'),('m33spec','J/ApJ/862/39')]:
  yield n+'.tsv','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urlencode({'-source':tab,'-c':f'{x} {y}','-c.rs':'160','-out.all':'','-out.max':5000})
def run(t):
 try:get(*t)
 except Exception as e:print('failed',str(e)[:120])
if __name__=='__main__':
 with ThreadPoolExecutor(7)as e:list(e.map(run,sweep()))
