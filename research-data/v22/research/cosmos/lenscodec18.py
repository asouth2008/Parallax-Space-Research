"""Lossless packing of big-endian float32 FITS words using unsigned modular differences. All NaN payloads and headers survive."""
from pathlib import Path
import hashlib, numpy as np,zlib
root=Path(__file__).resolve().parent/'raw'
def encode(raw):
 n=16000000;off=5760
 x=np.frombuffer(raw,dtype='>u4',count=4000000,offset=off).astype('uint32').reshape(2000,2000)
 x[:,1:]-=x[:,:-1];x[1:]-=x[:-1]
 data=x.astype('>u4').view('u1').reshape(-1,4).T.tobytes()
 return hashlib.sha256(raw).digest()+raw[:off]+data+raw[off+n:]
def decode(buf):
 t=buf[32:];off=5760;n=16000000
 x=np.frombuffer(t,dtype='u1',offset=off,count=n).reshape(4,-1).T.copy().view('>u4').astype('uint32').reshape(2000,2000)
 x=np.cumsum(x,axis=0,dtype='uint32');x=np.cumsum(x,axis=1,dtype='uint32')
 raw=t[:off]+x.astype('>u4').tobytes()+t[off+n:]
 if hashlib.sha256(raw).digest()!=buf[:32]:raise ValueError('Original FITS checksum mismatch')
 return raw
def restore(folder=root):
 for f in Path(folder).glob('*.fits.delta'):
  k=f.with_suffix('')
  if k.exists():
   if hashlib.sha256(k.read_bytes()).digest()!=f.read_bytes()[:32]:raise ValueError(f'Review existing file {k}')
  else:k.write_bytes(decode(f.read_bytes()))
if __name__=='__main__':restore()
