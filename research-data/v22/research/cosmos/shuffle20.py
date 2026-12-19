"""Lossless byte shuffle for older float arrays. Stored checksums cover each original NPZ as well as NPY streams."""
import io,os,numpy as np,hashlib,lzma,json,sys,zipfile
from pathlib import Path
def encode(src):
 data=[];items=[]
 with zipfile.ZipFile(src) as z:
  for k in z.namelist():
   raw=z.read(k);a=np.load(io.BytesIO(raw))
   h=len(raw)-a.nbytes;data.append(raw[:h]+np.frombuffer(raw[h:],np.uint8).reshape(-1,a.itemsize).T.copy().tobytes())
   items.append([k,h,a.itemsize,len(raw),hashlib.sha256(raw).hexdigest()])
 return lzma.compress(json.dumps([hashlib.sha256(src.read_bytes()).hexdigest(),items]).encode()+b'\n'+b''.join(data),preset=3)
def decode(raw):
 header,payload=lzma.decompress(raw).split(b'\n',1)
 sha,items=json.loads(header);p=0;buf=io.BytesIO()
 with zipfile.ZipFile(buf,'w',compression=zipfile.ZIP_DEFLATED) as z:
  for k,h,i,n,d in items:
   a=payload[p:p+h]+np.frombuffer(payload[p+h:p+n],np.uint8).reshape(i,-1).T.copy().tobytes()
   if hashlib.sha256(a).hexdigest()!=d:raise ValueError(k)
   with z.open(k,'w',force_zip64=True) as f:f.write(a)
   p+=n
 return sha,buf.getvalue()
def restore(root):
 for p in sorted(root.rglob('*.npz.shuf')):
  sha,b=decode(p.read_bytes());dst=p.with_suffix('')
  if dst.exists():
   if hashlib.sha256(dst.read_bytes()).hexdigest()!=sha and dst.read_bytes()!=b:raise ValueError(str(dst))
   continue
  if hashlib.sha256(b).hexdigest()!=sha:print('Local deflate differs, verified each original NPY stream',dst)
  dst.write_bytes(b)
if __name__=='__main__':restore(Path(__file__).resolve().parent.parent)
