from fetch29 import *
from cut29 import plane
from webb29 import cam
def sites():return json.load(open('raw/rgoal.json'))['results']
def cats():
 for r in sites():
  if r['program']==1098 and r['detector'] and r['exposure_start_time'][:10] in ['2026-12-18','2026-12-19']:
   n=r['fileSetName']+'_cat.parquet'
   yield n,'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+n
def jobs():
 for r in sites():
  if r['detector'] and r['search_pos'].startswith('202.'):yield plane,r,'m'+r['optical_element'][1:]
 yield get,*jw('j51',202.469,47.195)
 yield get,*jw('j51b',202.43,47.157)
 for r in json.load(open('raw/jfresh.json'))['data']:
  if r['proposal_id'] in ['9622','6827']:yield cam,r['obs_id'],r['s_ra'],r['s_dec'],46
 for k in ['f187n','f335m','f200w']:yield cam,'jw06555-o001_t001_nircam_clear-'+k,23.64,30.785,32
 for k in ['f770w','f1130w']:yield cam,'jw06555-o002_t001_miri_'+k,23.64,30.785,32
 for r in cats():yield get,*r
def do(a):
 try:a[0](*a[1:])
 except Exception as e:print(str(e)[:180])
if __name__=='__main__':
 with ThreadPoolExecutor(5) as ex:list(ex.map(do,jobs()))
