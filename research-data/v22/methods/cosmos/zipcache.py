import zipfile as z,hashlib,ctypes as c,zlib
from pathlib import Path
cache=Path('deflatecache');cache.mkdir(exist_ok=True)
d=c.CDLL('libdeflate.so.0')
d.libdeflate_alloc_compressor.restype=c.c_void_p
d.libdeflate_deflate_compress.argtypes=[c.c_void_p,c.c_char_p,c.c_size_t,c.c_void_p,c.c_size_t]
d.libdeflate_deflate_compress.restype=c.c_size_t
ctx=d.libdeflate_alloc_compressor(11)
def optimize(b):
 p=cache/hashlib.sha256(b).hexdigest()
 if not p.exists():
  s=c.create_string_buffer(len(b)+10000)
  n=d.libdeflate_deflate_compress(ctx,b,len(b),s,len(s));assert n
  out=s.raw[:n];assert zlib.decompress(out,-15)==b;p.write_bytes(out)
 return p.read_bytes()
class Block:
 def compress(self,data):self.stream=optimize(bytes(data));return b''
 def flush(self):return self.stream
old=z._get_compressor
def install():
 z._get_compressor=lambda method,level=None: Block() if method==z.ZIP_DEFLATED and level==111 else old(method,level)
if __name__=='__main__':
 zf=z.ZipFile('../Sky-research.zip')
 for f in sorted(zf.infolist(),key=lambda v:-v.compress_size):
  if f.compress_type==8 and f.file_size>160000 and f.filename!='sky.sqlite':
   optimize(zf.read(f));print(f.filename,flush=True)
