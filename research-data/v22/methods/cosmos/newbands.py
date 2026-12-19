from pathlib import Path
from astropy.table import Table
import concurrent.futures as cf,requests,hashlib,os
P=Path('continuum')
def fetch(kv):
 k,url=kv;p=P/k
 if p.exists():return
 try:
  with requests.get(url,stream=True,timeout=155) as r:
   r.raise_for_status()
   print(k,r.headers.get('Content-length'),flush=True)
   with open(str(p)+'.part','wb') as f:
    for z in r.iter_content(1024*512):f.write(z)
  os.rename(str(p)+'.part',p);Path(str(p)+'.url').write_text(url);print(k,p.stat().st_size,flush=True)
 except Exception as e:print(k,str(e)[:150],flush=True)
def mast(t):return 'https://mast.stsci.edu/api/v0.1/Download/file?uri='+str(t['dataURL'])
def run(d,n=3):
 with cf.ThreadPoolExecutor(n) as t:list(t.map(fetch,d.items()))
if __name__=='__main__':
 d={r['obs_id']+'.fits':mast(r) for r in Table.read('union/nir.ecsv') if r['obs_id'].endswith(('f470n','f444w'))}
 f=next(Path('union').glob('r01095*v01002001001001*parquet'))
 d[f.name.replace('cat.parquet','coadd.asdf')]=Path(str(f)+'.url').read_text().replace('cat.parquet','coadd.asdf')
 run(d)
