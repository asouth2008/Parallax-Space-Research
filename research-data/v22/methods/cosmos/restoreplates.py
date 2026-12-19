"""Refresh exact high-volume inputs to regenerate the plates. Never silently accept changed products."""
from pathlib import Path
import requests,hashlib,csv
def restore(dest,url,digest):
 dest.parent.mkdir(exist_ok=True,parents=True)
 if dest.exists():
  if hashlib.file_digest(dest.open('rb'),'sha256').hexdigest()!=digest:raise ValueError(str(dest)+' does not match the expected file')
  return
 tmp=dest.with_suffix(dest.suffix+'.part')
 with requests.get(url,stream=True,timeout=180) as resp:
  resp.raise_for_status()
  with tmp.open('wb') as f:
   for x in resp.iter_content(1<<20):f.write(x)
 if hashlib.file_digest(tmp.open('rb'),'sha256').hexdigest()!=digest:raise ValueError('Product changed, compare versions before use: '+url)
 tmp.replace(dest)
if __name__=='__main__':
 for r in csv.DictReader(open('records/sky_images.csv')):
  folder='../photometry/data' if r['field']=='Carina' and r['source'].endswith('.asdf') else 'union'
  restore(Path(folder)/r['source'],r['url'],r['sha256'])
 u=Path('union')
 restore(u/'spec.fits',(u/'spec.fits.url').read_text().strip(),(u/'specraw').read_text().split('sha256:')[1].split()[0])
 r=next(r for r in csv.DictReader(open('records/image_checks.csv')) if r['product']=='f1130w')
 restore(u/'f1130w.fits',(u/'f1130w.fits.url').read_text().strip(),r['file_sha256'])
