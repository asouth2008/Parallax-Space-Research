"""Fetch pinned targets without rerunning candidate selection. Stop on calibration drift."""
from collect31 import *
import numpy as np
from pathlib import Path
here=Path(__file__).resolve().parent
def rows(k):return list(csv.DictReader((here/(k+'.csv')).open()))
def obtain():
 Path('raw').mkdir(exist_ok=True);Path('out/figures').mkdir(exist_ok=True,parents=True)
 for a in rows('products'):
  k=a['id'];ra=a['ra'];dec=a['dec']
  if k.startswith('jw'):
   n=k.removesuffix('_i2d.fits')
   r=73 if n.startswith(('jw01783','jw03435')) else 46 if n.startswith('jw08527') else 38 if n.startswith('jw01837') else 30
   camera(n,float(ra),float(dec),r,bool(a['wht']))
   for tag in ['sci','wht']:
    if a[tag]:
     import ast
     assert sha(Path('raw',n+'.'+tag))==ast.literal_eval(a[tag])[2]
   assert sha(Path('raw',n+'.hdr'))==a['head']
  elif k.startswith('r0'):
   n=k.removesuffix('_cal.asdf');tag=n
   if n.startswith('r01089'):tag=('m' if ra=='202.469' else 'n')+n[-3:]
   if n.startswith('r01400'):
    tag='uds'+str([0,1,3,5,7,9,13][sorted([v['id'] for v in rows('products') if v['id'].startswith('r01400')]).index(k)])
   plane(dict(fileSetName=n,search_pos=ra+' '+dec,crds_context=a['context'],calibration_software_version=a['version'],filedate=a['filedate']),tag)
   assert json.loads(str(np.load(Path('raw',tag+'.npz'))['meta']))['sha256']==a['sha256']
  else:assert sha(get('co.fits.gz',a['url']))==a['sha256']
 candles=[]
 for a in rows('forecast'):
  k=a['id'];p=get(k,'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+k)
  assert sha(p)==a['sha256']
  candles.append(dict(fileSetName=k.removesuffix('_cat.parquet'),exposure_start_time=a['start'],exposure_end_time=a['end'],filedate=a['filedate'],crds_context=a['context'],detector='WFI01',optical_element='F129'))
 Path('raw/clock.json').write_text(json.dumps(dict(results=candles)))
if __name__=='__main__':obtain()
