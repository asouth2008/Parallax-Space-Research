import center20 as w
from pathlib import Path
import concurrent.futures as cf
V=Path('vault22');w.ch.V=w.V=V
w.centers['b452']=(266.83579749,-28.376672,140,.047)
def task(k):
 if not (V/(k+'.npy')).exists():
  try:w.get('b452',k)
  except Exception as e:print(k,repr(e),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as p:list(p.map(task,['jw10678-o129_t129_nircam_clear-'+k for k in ['f212n','f480m']]))
