"""Restore the used DSS FITS images on demand. Run restore_plates.py as well for 61 Cygni."""
from pathlib import Path
import csv,hashlib,requests
for r in csv.DictReader(open('records/pair_images.csv')):
 p=Path('pair',r['key']+'.fits')
 if p.exists():data=p.read_bytes()
 else:
  req=requests.get(r['url'],timeout=90);req.raise_for_status();data=req.content
 if hashlib.sha256(data).hexdigest()!=r['sha256']:raise ValueError('Source changed '+r['key'])
 if not p.exists():p.write_bytes(data)
