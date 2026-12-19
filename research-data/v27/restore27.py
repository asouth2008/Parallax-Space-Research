"""Retrieve the two earlier calibrated Pegasus W strips and Roman files with published hashes."""
from pathlib import Path
import subprocess,csv,hashlib,sys
from concurrent.futures import ThreadPoolExecutor
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def get(p,url,h,lo=None,hi=None):
 p=Path('raw',p)
 if not p.exists():
  part=p.with_suffix(p.suffix+'.part')
  rg=['-r',f'{lo}-{hi-1}','--max-filesize',str(hi-lo)] if hi else []
  subprocess.run(['curl','-fsSL','--retry','2','--max-time','240',url,*rg,'-o',str(part)],check=True)
  part.rename(p)
 assert sha(p)==h,p
 print(p,p.stat().st_size,flush=True)
def fetch(r):
 k=r['id']
 if r['read']=='SCI strip':
  get(k+'.head',r['url'],r['headerSHA'],0,int(r['headerBytes']))
  get(k+'.sci',r['url'],r['sha256'],int(r['startByte']),int(r['stopByte']))
 else:get(k,r['url'],r['sha256'])
if __name__=='__main__':
 v=[r for r in csv.DictReader(open(sys.argv[1])) if r['id'].endswith('parquet') or (r['program']=='7119' and r['filter'] in ['F090W','F150W'])]
 assert len(v)==38
 with ThreadPoolExecutor(5) as pool:list(pool.map(fetch,v[::-1]))
