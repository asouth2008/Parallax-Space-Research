from longer import cols,dtype
import numpy as np,zipfile as z,hashlib,zlib,json,pandas as pd,pyarrow.parquet as pq,shutil,os
from pathlib import Path
if __name__=='__main__':
 dest=Path('../Sky-data.zip');out=Path('../sky-union-build.zip')
 old=pd.read_csv('records/manifest.csv').iloc[:363]
 assert dest.stat().st_size==454476904
 extra=sorted(Path('union').glob('*cat.parquet'));assert len(extra)==51
 shutil.copyfile(dest,out)
 rows=[]
 with z.ZipFile(out,'a',z.ZIP_DEFLATED,compresslevel=4) as f:
  f.filelist.remove(f.NameToInfo.pop('manifest.csv'))
  for fp in extra:
   t=pq.read_table(fp,columns=cols)
   tm=t.schema.metadata[b'roman.meta.coadd_info.time_mean'].decode()
   name=fp.name;key='catalogs/%03d.bin'%(363+len(rows))
   raw=b''.join(t[k].to_numpy().astype(dtype(k),copy=False).tobytes() for k in cols)
   f.writestr(key,raw);r=f.getinfo(key)
   rows.append(dict(field='Orion' if '083m06' in name else 'COSMOS',name=name,time=tm,band=name.split('_')[4].upper(),file=key,n=len(t),start=r.header_offset+30+len(key),size=r.compress_size,original_sha256=hashlib.file_digest(fp.open('rb'),'sha256').hexdigest(),download=fp.with_suffix('.parquet.url').read_text()))
  a=pd.concat([old,pd.DataFrame(rows)],ignore_index=True)
  f.writestr('manifest.csv',a.to_csv(index=False))
  f.writestr('coverage.txt','The first 363 entries retain the original byte offsets. Entries 363 to 413 add Orion and COSMOS in the same format. See manifest.csv for selection and hashes. Repeated detections are not unique sources. NASA / STScI / Caltech-IPAC, Roman WFI via MAST.')
 with z.ZipFile(out) as f,out.open('rb') as b:
  assert not f.testzip()
  for r in a.itertuples():
   b.seek(r.start);assert zlib.decompress(b.read(r.size),-15)==f.read(r.file) and f.getinfo(r.file).file_size==r.n*64
 print(len(a),a.n.sum(),out.stat().st_size,a.groupby('field').n.agg(['size','sum']))
 assert out.stat().st_size<536870912 and a.name.is_unique
 a.to_csv('records/manifest.csv',index=False)
 Path('assets/obs').write_text(a[['field','name','time','band','n','start','size']].to_json(orient='records'))
 shutil.copystat(dest,out);os.replace(out,dest)
