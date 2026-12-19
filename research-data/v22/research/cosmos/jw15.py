from ulx15 import *
from matplotlib.path import Path as Region
def get():
 d={}
 for r in ready('n300').query('calib_level==3 and instrument_name=="NIRCAM/IMAGE" and dataRights=="PUBLIC"').itertuples():
  if r.filters not in ['F150W','F277W','F200W','F360M','F335M','F187N']:continue
  import numpy as np
  try:inside=Region(np.array(r.s_region.split()[1:],float).reshape(-1,2)).contains_point([p.ra.deg,p.dec.deg])
  except:inside='?'
  print(r.obs_id,inside,flush=True)
  if r.obs_id.startswith('jw09320-o009') and r.filters in ['F150W','F277W'] or r.obs_id.startswith('jw10046') and r.filters=='F360M':
   d[r.dataURL.split('/')[-1]]=mast+r.dataURL
 return d
if __name__=='__main__':fetch(get())
