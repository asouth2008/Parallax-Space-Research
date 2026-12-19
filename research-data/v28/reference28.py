"""Build a small lossless snapshot for independent offline recalculation."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo
def reference(target):
 with ZipFile(target,'x',compression=8) as z:
  names='earth.txt palma.txt green.txt denver.txt crf.csv qsoc.csv qso.csv orion.csv ori-JWST.json car-JWST.json'.split()
  for f in names+sorted(p.name for p in Path('raw').glob('jw*.meta')):
   z.writestr(ZipInfo(f,(2026,12,19,0,0,0)),Path('raw',f).read_bytes(),compress_type=8)
if __name__=='__main__':reference('out/reference28.zip')
