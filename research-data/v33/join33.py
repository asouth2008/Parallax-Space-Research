"""Create the exact SQLite release asset from the two tracked parts in order."""
from pathlib import Path
import sys,hashlib,json,shutil,sqlite3,tempfile
root=Path(__file__).resolve().parent
def check(p,r):
 with p.open('rb')as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 if p.stat().st_size!=r['bytes'] or h!=r['sha256']:raise ValueError(p)
def join(dest):
 m=json.loads((root/'RELEASE.json').read_text())
 if dest.exists():raise FileExistsError(dest)
 with tempfile.TemporaryDirectory(dir=dest.parent)as tmp:
  p=Path(tmp)/'sky.sqlite'
  with p.open('xb')as w:
   for entry in m['parts']:
    part=root/entry['path'];check(part,entry)
    with part.open('rb')as f:shutil.copyfileobj(f,w)
  check(p,m['assets']['sky.sqlite'])
  with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True)as db:assert db.execute('pragma integrity_check').fetchall()==[('ok',)]
  db.close();p.rename(dest)
 print('Verified SQLite',dest)
if __name__=='__main__':join(Path(sys.argv[1]).resolve())
