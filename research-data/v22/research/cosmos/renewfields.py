from get10band import pull
from newbands import *
import csv
def recover(download=True):
 for r in csv.DictReader(open('records/repeat_frames.csv')):
  p=(Path('union') if r['frame']=='8' else P)/r['product']
  if not p.exists() and download:
   if p.suffix=='.sci':pull(dict(obs_id=p.stem,dataURL=r['url'].split('uri=')[1]))
   elif p.parent==P:fetch((p.name,r['url']))
   else:
    from restoreplates import restore
    restore(p,r['url'],r['sha256'])
  assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==r['sha256'],p
  print(p,flush=True)
if __name__=='__main__':recover()
