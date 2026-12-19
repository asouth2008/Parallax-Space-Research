"""Additional searches for a December 18 Cygnus pointing and MIRI channel 2."""
from sweep26 import fetch,roman,caom
from get26 import download
from concurrent.futures import ThreadPoolExecutor
import json
if __name__=='__main__':
 q=roman([{'exposure_start_time':'>=2026-12-18'},{'exposure_start_time':'<2026-12-19'},{'exposure_type':'WFI_IMAGE'}],['312.83 44.266','314.55 43.79','314.40 43.79','314.65 43.87','314.81 43.85','314.25 43.61','314.25 43.88'])
 names=[r['obs_id']+'_s3d.fits' for r in json.load(open('recentjw.json'))['data'] if r['proposal_id']=='8213' and 'ch2-short' in r['obs_id']]
 with ThreadPoolExecutor(5) as pool:
  a=pool.submit(fetch,('cygnus',q))
  b=pool.submit(fetch,('prior',caom(proposal_id=['8213'])))
  list(pool.map(download,names))
