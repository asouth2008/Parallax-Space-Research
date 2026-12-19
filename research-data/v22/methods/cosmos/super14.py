from fetch14 import *
from astropy.time import Time
import numpy as np,pandas as pd
base='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='
def selected():
 t=Table.read(P/'supernova.ecsv').to_pandas()
 z=t[t.fileSetName.str.contains('_wfi')].sort_values('exposure_start_time')
 for k in ['F158','F106','F213']:
  for j in [1,3,5]:
   for epoch in ['2026-11-05','2026-11-16']:
    x=z[(z.optical_element==k)&(z.fileSetName.str.contains('_000%d_wfi'%j))&(z.exposure_start_time.str.slice(0,10).between(epoch,'2026-11-06' if epoch.endswith('05') else '2026-11-17'))]
    if len(x)==0:continue
    r=x.iloc[0];n=r.fileSetName+'_cal.asdf'
    yield n,base+n
if __name__=='__main__':
 d=list(selected());print(len(d),[n for n,u in d],flush=True)
 src.fetch(dict(d))
