from fieldlight11 import *
from retrieve12 import roman12
from pathlib import Path
from recover11 import pull
b=pd.read_csv(R/'beam_sources.csv',dtype={'source_id':str})
assert (q.name.values==b.name[:470].values).all()
def measure():
 out=[]
 for url,name in roman12():
  p=P/name
  if not p.exists():pull((url,name))
  l=manifest[manifest.name.eq(name.replace('coadd.asdf','cat.parquet'))].iloc[0]
  with asdf.open(p) as f:
   v=f['roman'];w=v['meta']['wcs'];src=np.array(v['data']).copy();src[np.asarray(v['weight'])<=0]=np.nan
   x=stamps(b,lambda a,d:w.invert(a,d,with_bounding_box=False),src)
   key='R'+str(manifest.index[manifest.name==name.replace('coadd.asdf','cat.parquet')][0])
   print(key,name,np.isfinite(src).sum(),np.isfinite(x).mean(),np.isfinite(x[10]).mean(),flush=True)
   np.save(C/(key+'.npy'),x)
   out.append(dict(key=key,product=name,url=url,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),day=l.time,band=l.band,overlap=np.isfinite(x).mean()))
 save('roman_repeat12',pd.DataFrame(out))
if __name__=='__main__':measure()
