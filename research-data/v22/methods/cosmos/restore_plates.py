"""Optional restoration of primary inputs from their URLs. Never overwrite a different file."""
import csv,json,base64,hashlib,requests
from pathlib import Path
from urllib.parse import urlparse
def rows(f):return csv.DictReader(open('records/'+f+'.csv'))
def restore(n,r):
 p=Path('par',n)
 if p.exists():b=p.read_bytes()
 elif n.endswith('_1024_HMII.jpg') and (src:=Path('assets/check'+n[:15])).is_file():
  b=base64.b64decode(json.loads(src.read_text()).split(',')[1])
 else:
  h=requests.get(r['url'].strip(),timeout=90);h.raise_for_status();b=h.content
 if hashlib.sha256(b).hexdigest()!=r['sha256']:raise ValueError('Source changed: '+n)
 if not p.exists():p.write_bytes(b)
for r in rows('plate_sources'):restore(r['key']+'.fits',r)
for r in rows('solar_sources'):restore(urlparse(r['url'].strip()).path.split('/')[-1],r)
