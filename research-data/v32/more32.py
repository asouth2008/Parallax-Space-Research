from images32 import *
from astropy.io import fits
from astropy.wcs import WCS
def more():
 yield get,*jw('tri',23.53194,30.77457)
 for r in read('webb'):
  if r['proposal_id']=='9622' and '-o009_' in r['obs_id']and 'nircam'in r['obs_id']:yield camera,r['obs_id'],23.53194,30.77457,20
 for tag in ['jw08564-o002_t003_miri_f560w','jw07973-o001_t001_miri_f770w']:
  with fits.open('raw/'+tag+'.hdr')as f:
   x,y=map(float,WCS(f[1].header).world_to_pixel_values(24,14))
   x,y=map(float,WCS(f[1].header).pixel_to_world_values(540,520))
  for r in read('webb'):
   if r['obs_id'].startswith(tag[:17]):yield camera,r['obs_id'],x,y,32
if __name__=='__main__':
 with ThreadPoolExecutor(4)as a:list(a.map(run,more()))
