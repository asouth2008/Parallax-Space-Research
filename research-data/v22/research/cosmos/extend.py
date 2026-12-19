from longer import *
from zipfile import ZipFile,ZIP_DEFLATED
import shutil
dest='../Sky-data.zip'
def decode(z,r):
 b=z.read(r.file);off=0;a={}
 for k in cols:
  a[k]=np.frombuffer(b,dtype=dtype(k),count=r.n,offset=off);off+=a[k].nbytes
 assert off==len(b)
 return a
if __name__=='__main__':
 path='../extended.tmp'
 old=pd.read_csv('records/manifest.csv').iloc[:301]
 assert os.stat(dest).st_size==385778262
 shutil.copy2(dest,path)
 rows=[]
 with ZipFile(path,'a',ZIP_DEFLATED,compresslevel=2) as z:
  z.filelist.remove(z.NameToInfo.pop('manifest.csv'))
  for n in (p/'requested').read_text().splitlines():
   row=json.loads((p/(n+'.json')).read_text());k='catalogs/%03d.bin'%(len(old)+len(rows))
   z.writestr(k,zlib.decompress((p/(n+'.z')).read_bytes()));info=z.getinfo(k)
   rows.append(dict(row,file=k,start=info.header_offset+30+len(k),size=info.compress_size))
  df=pd.concat([old,pd.DataFrame(rows)],ignore_index=True);assert df.name.is_unique
  z.writestr('manifest.csv',df.to_csv(index=False))
 with ZipFile(path) as z,open(path,'rb') as f:
  assert z.testzip()==None
  for r in df.itertuples():
   f.seek(r.start);assert zlib.decompress(f.read(r.size),-15)==z.read(r.file) and z.getinfo(r.file).file_size==64*r.n
 df.to_csv('records/manifest.csv',index=False);Path('assets/obs').write_text(df[['field','name','time','band','n','start','size']].to_json(orient='records'))
 print(os.stat(path).st_size,len(df),df.n.sum(),df.groupby('field').n.agg(['size','sum']))
 os.replace(path,dest)
