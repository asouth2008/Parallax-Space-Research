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
 if x is None:q['params']['filters'].append(dict(paramName='t_obs_release',values=[dict(min=61386,max=61394)]))
 else:q['service']+='.Position';q['params']['position']=f'{x}, {y}, 0.0002'
 return tag+'.json',mast,['--data-urlencode','request='+json.dumps(q)]
def survey():
 for k,t in [('pn','J/MNRAS/369/120'),('sanders','J/ApJ/758/133')]:yield viz(k,t)
 for k,p in [('hi2','0912.4133')]:yield k+'.pdf','https://arxiv.org/pdf/'+p
 yield roman('rfresh',[{'exposure_start_time':'>=2026-12-12'},{'exposure_start_time':'<2026-12-20'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI09'}])
 yield roman('rfile',[{'filedate':'>=2026-12-12'},{'filedate':'<2026-12-20'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI09'}])
 pts=['10.68471 41.26875','10.6743 40.8652','10.092 41.6853','11.2 41.9','23.462 30.66','23.640 30.785','136.35380362 -70.06509319','55.566163 -47.218395','264.343789 73.128312','148.888 69.065','13.1867 -72.8286','210.802 54.349','202.469 47.195']
 yield roman('rgoal',[],pts)
 yield roman('only1098',[{'detector':'WFI01'},{'program':1098}],['136.35380362 -70.06509319'])
 yield jw('jfresh')
 for k,x,y in [('j31',10.68471,41.26875),('j33',23.462,30.66),('j604',23.64,30.785),('j32',10.6743,40.8652),('j205',10.092,41.6853)]:yield jw(k,x,y)
if __name__=='__main__':
 with ThreadPoolExecutor(6) as e:list(e.map(lambda r:get(*r),survey()))
