"""Validate a v33 archive and the two external assets. No network."""
from pathlib import Path
from zipfile import ZipFile
import sys,json,hashlib,struct,sqlite3,re,base64,gzip
def h(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def compare(p,q):
 def split(s):
  parts={}
  def read(m):
   name=m[1];v=m[2].replace('<\\/','</')
   parts[name]=gzip.decompress(base64.b64decode(v[1:])) if v.startswith('~') else v.encode()
   return '<payload '+name+'>'
  static=re.sub(r'<script type="application/octet-stream" id="payload-([^"]+)">(.*?)</script>',read,s,flags=re.S)
  return static,parts
 a,x=split(p.read_text());b,y=split(q.read_text())
 assert x and x==y and a==b
 print('Matched static viewer and',len(x),'decoded payloads')
if __name__=='__main__':
 if len(sys.argv)==3:
  compare(*map(Path,sys.argv[1:]));sys.exit()
 research,html,sky,db=map(Path,sys.argv[1:])
 assert h(sky)=='0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1'
 with ZipFile(research) as z:
  sums={r[66:]:r[:64] for r in z.read('SHA256SUMS.txt').decode().splitlines()}
  assert len(set(z.namelist()))==len(z.namelist())
  assert set(sums)==(set(z.namelist())-{'SHA256SUMS.txt'})|{'Sky-data.zip','Parallax-v33.html'}
  assert sums.pop('Sky-data.zip')==h(sky) and sums.pop('Parallax-v33.html')==h(html)
  assert h(db)==sums['sky.sqlite']
  for name,v in sums.items():
   with z.open(name) as f:assert hashlib.file_digest(f,'sha256').hexdigest()==v,name
  print(len(sums)+2,'hashes checked including viewer and Sky-data.zip')
  o=json.loads(z.read('cosmos/assets/obs'))
 assert len(o)==414 and sum(r['n'] for r in o)==10845215
 with ZipFile(sky) as z:
  for k,r in enumerate(o):
   i=z.getinfo(f'catalogs/{k:03d}.bin')
   z.fp.seek(i.header_offset+26)
   assert r['start']==i.header_offset+30+sum(struct.unpack('<HH',z.fp.read(4)))
   assert r['size']==i.compress_size and 64*r['n']==len(z.read(i))
 with sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True) as c:
  assert c.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
  for table,n in dict(products33=40,swap33=227,audit33=227,apertures33=7,knots33=24,peaks33=12,rim33=36,screen33=6,series33=227,sight33=10,stress33=32,training33=15,windows33=1151,release33=212,status33=2,f12933=254,anchors33=3,clock33=9,fields33=39,checks33=4,activity33=14,time_atlas33=10876,lens33=30,hold33=4,gaslink33=1151,sectors33=36,products32=96,tiles32=181,gas32=1152,colors32=112,counterparts32=4,south32=86,strict32=17,checksouth32=13,sweep32=162,status32=45,anchors32=7,doppler32=1151,echoes32=12,tri32=108,layers32=4,time_atlas32=10873,products31=79,public31=89,deep31=318,colors31=8,time_atlas31=10866,beam31=1151,delay31=8,sequence31=254,visits31=30,time_atlas30=10864,products30=28,gas30=676,images30=4,clock30=190,slit30=16,robustness30=20,perspective29=8,time_atlas29=10862,products29=22,spin_orbit29=48,neighbors29=384,modulation29=190,lanes29=1159,pairs29=90,tracers29=2821,paths28=10860,products28=33,geometry28=724,entity28=10,relation28=11,encounter28=24,anchors28=131,visits28=8,registration28=70,contacts28=32,epochs28=15,products27=61,time_atlas27=10856,context27=252,registered27=2523,detectors27=34,transits27=113,control27=116,webb27=234,sites27=1848,fresh27=209,recovery27=72,photometry27=12,windows27=72,time_atlas26=10854,sites26=382,fresh26=209,webb26=190,products26=62,fields26=85,cyg_pairs26=1384,peg_pairs26=648,apertures26=36,time_atlas25=10853,products25=204,changes25=24,roman25=51,spectrum25=11,webb25=848,sites25=1848,pulse_curves25=83,peg_matches25=76,time_atlas24=10849,time_atlas23=10844,products24=69,curve24=41,roman_release24=9536,wfi01_24=2015,webb24=45,photometry24=30).items():
   assert c.execute('SELECT COUNT(*) FROM '+table).fetchone()[0]==n
 print('414 offsets, all record lengths and SQLite counts verified')
