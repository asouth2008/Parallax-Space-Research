"""Recompute all new analyses in a temporary folder without downloading or modifying the data."""
from pathlib import Path
import sqlite3,os,tempfile,shutil
import pandas as pd,numpy as np
from repeat20 import repeat
from native20 import native
from pair20 import pair
from stretch20 import solve_des
from signal20 import solve
from group20 import group
from join20 import more
root=Path.cwd()
db=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for k,n in [('time_atlas',10842),('wfi_watch',995),('hst_webb',6035),('io_residual',365),('crossing_mass',4)]:
 assert db.execute('select count(*) from '+k).fetchone()[0]==n
for (v,) in db.execute("select name from sqlite_master where type='view'"):db.execute('select * from "'+v+'" limit 0')
assert db.execute('pragma quick_check').fetchone()==('ok',)
def replay():
 os.mkdir('assets');os.mkdir('records');os.mkdir('vault20')
 for p in (root/'vault20').glob('*'):
  if p.name in ('members.csv','locations.csv','native.npz','despos.csv','deswidth.csv') or p.name.startswith('sun') and p.suffix=='.txt':shutil.copy(p,'vault20')
 for k in ['cloud_stars','cloud_catalogs']:shutil.copy(root/'records'/(k+'.csv'),'records')
 repeat();native();pair();solve_des();solve();group();more()
 for name in (root/'names20').read_text().split():
  p=Path('records',name+'.csv')
  x=pd.read_csv(p);y=pd.read_csv(root/p)
  pd.testing.assert_frame_equal(x,y,check_dtype=False,atol=1e-6,rtol=2e-6)
  print('verified',name,len(x),flush=True)
 for k in ['roman_drift','wfi_trends']:
  a=pd.read_csv('records/'+k+'.csv').pivot(index='id',columns=['band','chip'],values='mag').dropna()
  assert list(a[(a.min(axis=1)>.10)|(a.max(axis=1)<-.1)].index)==([184,452] if k=='roman_drift' else [452])
try:
 with tempfile.TemporaryDirectory() as p:
  os.chdir(p);replay()
finally:os.chdir(root)
