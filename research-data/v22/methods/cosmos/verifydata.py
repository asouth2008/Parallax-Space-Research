from pathlib import Path
import zipfile,zlib,hashlib,pandas as pd,numpy as np,pyarrow.parquet as pq,glob
m=pd.read_csv('records/manifest.csv')
fp=open('../Sky-data.zip','rb');fns=glob.glob('../log/catalogs/*.parquet')+glob.glob('../photometry/data/*parquet')+glob.glob('../photometry/hold/data/*parquet')+glob.glob('../photometry/color/data/*parquet')+glob.glob('data/*parquet')
paths={Path(f).name:f for f in fns}
errors=[]
for r in m.itertuples():
 fp.seek(r.start);b=zlib.decompress(fp.read(r.size),-15);n=r.n
 assert len(b)==64*n
 if r.name not in paths:
  assert r.Index>=301 and zlib.decompress(Path('obs2/'+r.name+'.z').read_bytes())==b
  continue
 t=pq.read_table(paths[r.name],columns=['label','ra','dec','psf_flux','fwhm','nn_distance'])
 for key,offset,dt in [('label',16,'<i4'),('ra',0,'<f8'),('dec',8,'<f8'),('psf_flux',20,'<f4'),('fwhm',60,'<f4'),('nn_distance',36,'<f4')]:
  a=np.frombuffer(b,dtype=dt,count=n,offset=n*offset);assert np.array_equal(a,t[key].to_numpy(),equal_nan=True)
print('all files passed',len(m),m.n.sum())
print('max raw chunk bytes',64*m.n.max())
