from fetch30 import *
from webb29 import cam
def action(k):
 if k=='new':
  from fetch29 import roman
  return get(*roman('inventory',[{'exposure_start_time':'>=2026-12-12'},{'exposure_start_time':'<2026-12-21'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI09'}]))
 return cam(k,24.17613,15.7508,28)
if __name__=='__main__':
 jobs=['new']+[r['obs_id'] for r in csv.DictReader(open(Path(__import__('sys').argv[1])/'webb.csv')) if r['target_name'] in ['phantom_rim_1B','phantom_rim_localBG']]
 with ThreadPoolExecutor(5) as e:list(e.map(action,jobs))
