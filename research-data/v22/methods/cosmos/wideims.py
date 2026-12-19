from unionfetch import *
import requests,hashlib,os,concurrent.futures as cf
def get(kv):
 k,url=kv;p=Path('union',k)
 if p.exists():return
 try:
  with requests.get(url,stream=True,timeout=240) as r:
   r.raise_for_status()
   with open(str(p)+'.part','wb') as f:
    for z in r.iter_content(1024*512):f.write(z)
  os.rename(str(p)+'.part',p);Path(str(p)+'.url').write_text(url);print(k,p.stat().st_size,flush=True)
 except Exception as e:print(k,str(e)[:145],flush=True)
if __name__=='__main__':
 q={}
 for pattern in ['r01083*001002*57_f213*parquet','r01095*v01002001002002*parquet','r01083*002002*57_f062*parquet']:
  f=next(Path('union').glob(pattern));q[f.name.replace('cat.parquet','coadd.asdf')]=Path(str(f)+'.url').read_text().replace('cat.parquet','coadd.asdf')
 with cf.ThreadPoolExecutor(3) as t:list(t.map(get,q.items()))
