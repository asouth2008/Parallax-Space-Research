from colors11 import *
from recover11 import pull
from concurrent.futures import ThreadPoolExecutor
def members():
 for i in range(410,414):
  p=P/manifest.name[i].replace('cat.parquet','coadd.asdf')
  with asdf.open(p) as f:
   v=f['roman'];m=v['meta'];bits=int(v['context'][0,1295,1935])
   print(i,m['resample']['members'],bits,flush=True)
   for j,name in enumerate(m['resample']['members']):
    if (1<<j)&bits:
     yield i,j,name,manifest.download[i].split('=')[0]+'='+name
if __name__=='__main__':
 with ThreadPoolExecutor(4) as ex:
  fs=[ex.submit(pull,(u,n)) for i,j,n,u in members()]
  for x in fs:x.result()
