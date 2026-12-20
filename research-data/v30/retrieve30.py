"""Use the archived v29 cutout implementations, with explicit product selections."""
from fetch30 import *
from cut29 import plane
from webb29 import cam
import sys
def listjobs():
 for r in json.load(open(R/'sweep.json'))['results']:
  if r['search_pos'].startswith('202.469') and r['detector'] and r['optical_element'].startswith('F'):yield plane,r,'m'+r['optical_element'][1:]
 for f in ['f1130w','f2100w']:yield cam,'jw03435-o002_t001_miri_'+f,202.469,47.195,38
 for t,f in [('o007_t018_miri_','f770w'),('o003_t009_nircam_clear-','f300m'),('o003_t009_nircam_clear-','f187n'),('o003_t009_nircam_clear-','f115w')]:yield cam,'jw01783-'+t+f,202.469,47.195,44
 for r in csv.DictReader(open(Path(sys.argv[1])/'webb.csv')):
  if r['target_name'] in ['Greebo-Repeated']:yield cam,r['obs_id'],float(r['s_ra']),float(r['s_dec']),27
def primary(t):
 try:t[0](*t[1:])
 except Exception as e:print('error',str(e)[:165])
if __name__=='__main__':
 with ThreadPoolExecutor(5) as pool:list(pool.map(primary,listjobs()))
