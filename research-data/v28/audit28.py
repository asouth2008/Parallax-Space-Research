"""Recalculate geometry, spectral tests, checks against saved tracks and encounter trials offline."""
from pathlib import Path
import tempfile,sys,zipfile,json,subprocess,os,sqlite3,hashlib,csv
from math import isclose,hypot
here=Path(__file__).resolve().parent
base=Path(sys.argv[1]).resolve()
evidence=here/'evidence28'
if not evidence.exists():evidence=here.parent/'cosmos/assets/evidence28'
graph=json.loads(evidence.read_text())
def check(path):
 with (here/path).open() as f:a=list(csv.DictReader(f))
 with (Path('out')/path).open() as f:b=list(csv.DictReader(f))
 assert len(a)==len(b)
 for x,y in zip(a,b):
  for k,v in x.items():
   if v!=y[k]:assert isclose(float(v),float(y[k]),abs_tol=1e-7),[k,v,y[k]]
 print(path,len(a),'rows matched')
with tempfile.TemporaryDirectory() as t:
 os.chdir(t)
 Path('out').mkdir()
 with zipfile.ZipFile(here/'reference28.zip') as z:
  for k in z.namelist():
   assert '/' not in k and '..' not in k
   z.extract(k,'raw')
 for r in csv.DictReader((here/'products.csv').open()):
  p=Path('raw')/r['id']
  if p.exists():assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
 import limb28 as j,knots28 as o,gravity28 as g
 j.c=j.db(base);s=j.spectrum();r=j.limb()
 assert s['ratios']==graph['j']['ratios']
 assert r['sites']==graph['j']['sites']
 for k in ('contacts.csv','lines.csv'):check(k)
 a=o.geometry(j.c)
 for k in ('closest.csv','anchors.csv','epochs.csv','visits.csv'):check(k)
 sys.argv[1]=str(base);g.shells()
 for k in ('gravity.csv','sensitivity.csv'):check(k)
 print('Checked spectrum, JPL tracks, Orion vectors and M31 motion models')
