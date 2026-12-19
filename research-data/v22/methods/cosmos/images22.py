import center20 as web,wfi20 as roman,extra20 as ex
from pathlib import Path
from astropy.table import Table
import concurrent.futures as cf
V=Path('vault22')
web.ch.V=web.V=roman.V=ex.V=V
web.centers['sn87']=(83.86661458,-69.26974,110,.026)
def jw(k):
 try:
  if not (V/(k+'.npy')).exists():web.get('sn87',k)
 except Exception as e:print(k,repr(e),flush=True)
def wfi():
 t=ex.downloads('brick')
 for k in ['r0105405','r0105403','r0105404']:
  s=t[t.fileSetName.str.startswith(k)&t.optical_element.isin(['F184','F213','F158'])&(~t.fileSetName.str.contains('wfi11') if '05'!=k[-2:] else True)]
  ex.get(s)
  for n in s.fileSetName:
   try:
    name=n+'_cal.asdf'
    if not (V/name).exists():continue
    roman.project('brick',name,96)
   except Exception as e:print(name,repr(e))
if __name__=='__main__':
 t=Table.read('vault18/sn87JWST.ecsv').to_pandas()
 with cf.ThreadPoolExecutor(4) as pool:
  fs=[pool.submit(wfi)]+[pool.submit(jw,k) for k in t[(t.calib_level==3)&(t.instrument_name=='NIRCAM/IMAGE')&t.filters.isin(['F150W','F200W','F356W','F444W'])].obs_id]
  for f in fs:f.result()
