from pathlib import Path
import lzma,zipfile,struct,hashlib
def fitbytes(b):
 cache=Path('deflatecache');cache.mkdir(exist_ok=True)
 f=cache/(hashlib.sha256(b).hexdigest()+'.lzma')
 if not f.exists():
  p=lzma._encode_filter_properties({'id':lzma.FILTER_LZMA1,'preset':2})
  out=struct.pack('<BBH',9,4,len(p))+p+lzma.compress(b,format=lzma.FORMAT_RAW,filters=[{'id':lzma.FILTER_LZMA1,'preset':2}])
  assert zipfile.LZMADecompressor().decompress(out)==b
  f.write_bytes(out)
 return f.read_bytes()
class Block:
 def compress(self,b):self.data=fitbytes(b);return b''
 def flush(self):return self.data
def install():
 old=zipfile._get_compressor
 zipfile._get_compressor=lambda method,level=None:Block() if method==zipfile.ZIP_LZMA else old(method,level)
if __name__=='__main__':
 with zipfile.ZipFile('../Sky-research.zip') as z:
  total=0
  for r in z.infolist():
   if r.filename.endswith('.fits') and r.file_size>1000000:
    t=r.compress_size-len(fitbytes(z.read(r)));total+=t;print(r.filename,t,total,flush=True)
