"""Public primary-source queries for the v30 snapshot. Run from a fresh directory."""
from pathlib import Path
import json,hashlib,subprocess,os,csv
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode
R=Path('raw');R.mkdir(exist_ok=True);O=Path('out');O.mkdir(exist_ok=True)
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def get(n,url,args=[],limit=180):
 p=R/n
 if p.is_file():return p
 tmp=R/(n+'.tmp')
 try:subprocess.run(['curl','-fsSL','--max-time',str(limit),*args,url,'-o',str(tmp)],check=True)
 except Exception as e:print('failed',n,str(e)[:105],flush=True);return
 tmp.rename(p);print(n,p.stat().st_size,flush=True);return p
def query(name,coll,x,y,r=.0003):
 q=dict(service='Mast.Caom.Filtered.Position',format='json',params=dict(columns='obsid,obs_id,proposal_id,target_name,filters,t_min,t_max,t_obs_release,s_ra,s_dec,t_exptime,calib_level,instrument_name,dataproduct_type,dataRights',filters=[dict(paramName=k,values=v) for k,v in dict(obs_collection=[coll],dataproduct_type=['image']).items()],position=f'{x}, {y}, {r}'),pagesize=5000,page=1)
 return name+'.json','https://mast.stsci.edu/api/v0/invoke',['--data-urlencode','request='+json.dumps(q)]
def roman(name,pts,conds=[]):
 q=dict(conditions=conds,limit=10000,skip_count=True,target=pts,radius=.1,radius_units='arcseconds',select_cols="fileSetName filedate program program_title exposure_start_time optical_element detector ra dec calibration_software_version effective_exposure_time crds_context exposure_end_time productLevel exposure_type data_release_id".split())
 return name+'.json','https://mast.stsci.edu/search/roman/api/v0.1/search',['-H','Content-Type: application/json','-d',json.dumps(q)]
def jobs():
 for n,k,x,y,r in [('hst','HST',202.918,36.46999,.003),('m51','JWST',202.469,47.195,.0003),('j1331','JWST',202.918,36.46999,.002),('c','JWST',136.35380362,-70.06509319,.0004),('n','JWST',23.64,30.785,.0003)]:yield query(n,k,x,y,r)
 yield roman('clock',['136.35380362 -70.06509319'])
 yield roman('sweep',['202.469 47.195','202.918 36.46999','23.64 30.785','55.566163 -47.218395','264.343789 73.128312','266.532881 -28.703762','266.534282 -28.702446','266.83580 -28.37667'])
 yield 'co.fits.gz','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/paws-pdbi+30m-12co10-1as-mom0.fits.gz'
 yield 'readme.txt','https://www.iram.fr/ILPA/LP003/readme.txt'
 for k,p in [('trick','1609.05477'),('padave','2608.16802')]:yield k+'.pdf','https://arxiv.org/pdf/'+p
if __name__=='__main__':
 with ThreadPoolExecutor(6) as e:list(e.map(lambda a:get(*a),jobs()))
