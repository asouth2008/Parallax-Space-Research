from detector import get,D
import hashlib,csv
from renewfields import recover
if __name__=='__main__':
 recover()
 rows=list(csv.DictReader(open('records/detector_flux.csv')))
 get([t['product'] for t in rows])
 for t in rows:
  k=t['product']
  assert hashlib.file_digest((D/(k+'.sci')).open('rb'),'sha256').hexdigest()==t['sha256'],k
 print(len(rows),'detector SCI prefixes verified')
