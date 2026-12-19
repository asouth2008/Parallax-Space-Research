from center20 import *
import wfi20,extra20,scan20
V=Path('vault21')
def collect():
 pts['brick']=(266.535,-28.705);centers['brick']=(*pts['brick'],120,.088)
 import center20
 ch.V=wfi20.V=extra20.V=center20.V=V
 t=read('brickJWST')
 j=t[t.obs_id.str.startswith('jw02221-o001')&t.instrument_name.str.startswith('NIRCAM')].obs_id
 r=wfi20.obtain('brick');print(r.fileSetName,flush=True)
 def web(k):
  if not (V/(k+'.npy')).exists():get('brick',k)
 def roman():
  extra20.get(r)
  for k in r.fileSetName:
   try:wfi20.project('brick',k+'_cal.asdf',96)
   except Exception as e:print('roman',repr(e),flush=True)
 with cf.ThreadPoolExecutor(4) as pool:
  jobs=[pool.submit(roman)]+[pool.submit(web,k) for k in j]
  for job in jobs:
   try:job.result()
   except Exception as e:print('error',repr(e),flush=True)
if __name__=='__main__':collect()
