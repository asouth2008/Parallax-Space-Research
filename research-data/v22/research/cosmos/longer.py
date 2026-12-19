from pathlib import Path
from astropy.table import Table
from concurrent.futures import ThreadPoolExecutor
import pandas as pd,numpy as np,requests,io,zlib,hashlib,json,pyarrow.parquet as pq,os
p=Path('obs2');p.mkdir(exist_ok=True)
cols='ra dec label psf_flux psf_flux_err aper02_flux aper04_flux nn_distance warning_flags image_flags psf_flags kron_flux kron_flux_err fwhm'.split()
def dtype(c):return '<f8' if c in ('ra','dec') else '<i4' if c=='label' or c.endswith('flags') else '<f4'
def pack(n):
 url='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='+n
 try:
  if (p/(n+'.json')).exists():return
  b=requests.get(url,timeout=120);b.raise_for_status()
  t=pq.read_table(io.BytesIO(b.content),columns=cols)
  tm=t.schema.metadata[b'roman.meta.coadd_info.time_mean'].decode()
  v=b''.join(t[c].to_numpy().astype(dtype(c),copy=False).tobytes() for c in cols)
  assert len(v)==len(t)*64
  binary=p/(n+'.z');binary.write_bytes(zlib.compress(v,2))
  raw=zlib.decompress(binary.read_bytes())
  off=0
  for c in cols:
   a=np.frombuffer(raw,dtype=dtype(c),count=len(t),offset=off);off+=a.nbytes
   assert np.array_equal(a,t[c].to_numpy().astype(dtype(c)),equal_nan=True)
  row=dict(field='LMC',name=n,time=tm,band='F146',n=len(t),original_sha256=hashlib.sha256(b.content).hexdigest(),download=url)
  (p/(n+'.json')).write_text(json.dumps(row));print(n,tm,len(t),flush=True)
 except Exception as e:print('error',n,str(e)[:90],flush=True)
if __name__=='__main__':
 t=Table.read('planets/l20186.ecsv').to_pandas()
 a=t[t.fileSetName.str.endswith('_f146')&t.fileSetName.str.contains('_p_')].copy()
 a['file']=a.fileSetName+'_cat.parquet'
 old=pd.read_csv('records/manifest.csv').iloc[:301]
 a=a[~a.file.isin(old.name)&(a.exposure_time>0)]
 rare=a[a.file.str.startswith(('r01028','r01041','r01047'))]
 early=a[a.file.str.startswith('r01006')]
 late=a[a.file.str.startswith('r01018')&(a.exposure_start_time>'2026-11-30T20:36:00')]
 print('candidates',len(rare),len(early),len(late),flush=True)
 files=list(rare.file)+list(early.iloc[::3].file)
 (p/'requested').write_text('\n'.join(files))
 with ThreadPoolExecutor(5) as ex:list(ex.map(pack,files))
