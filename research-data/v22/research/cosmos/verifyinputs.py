from pathlib import Path
import hashlib,csv
from newbands import *
from getcw import pull
def check(retrieve=False):
 for table in ['beam_frames','old_frames','jet_frames']:
  for r in csv.DictReader(open('records/'+table+'.csv')):
   p=(Path('union') if r['product'].endswith('f158_coadd.asdf') else P)/r['product']
   if not p.exists() and retrieve:
    if p.suffix=='.sci':pull(dict(obs_id=p.stem,dataURL=r['url'].split('uri=')[1]))
    elif p.parent==P:fetch((p.name,r['url']))
    else:
     from restoreplates import restore
     restore(p,r['url'],r['sha256'])
   assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==r['sha256'],p
   print(p,flush=True)
if __name__=='__main__':
 import sys
 check('--download' in sys.argv)
