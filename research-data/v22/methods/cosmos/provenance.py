from pathlib import Path
import hashlib,csv
items=[]
for fn in sorted(Path('raw').glob('*.url')):
 p=fn.with_suffix('')
 if not p.exists() or p.stat().st_size==0:continue
 if 'glafic' in p.name and p.stat().st_size!=130936320:continue
 if p.suffix not in ('.fits','.txt','.tsv','.pdf','.md','.jpg') and p.name not in ['lensviz','planet','hff','ssc']:continue
 items.append([str(p),p.stat().st_size,hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),fn.read_text().strip()])
with open('records/source_urls.csv','w') as f:
 w=csv.writer(f);w.writerow(['path','bytes','sha256','url']);w.writerows(items)
