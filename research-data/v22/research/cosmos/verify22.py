"""Rebuild and verify the new data entirely from archived numeric inputs."""
from pathlib import Path
from brick22 import roman
from edge22 import edge
from native22 import check
from psf22 import profiles
from phase22 import phase
from groups22 import groups
from centers22 import centers
from tie22 import tie
from ramp22 import ramps
from ring22 import ring
from control22 import check as control
from paths22 import solve
from signals22 import radio,chirp
import sqlite3,tempfile,os,shutil,pandas as pd
root=Path.cwd()
conn=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for name,n in dict(time_atlas=10842,wave_mass=282,probe_sky=60,burst_sky=96,radio_spin=155,ring_evidence=12,repeat_core=54,brick_shift=300,brick_survey=2918).items():
 assert conn.execute('select count(*) from '+name).fetchone()[0]==n
for k, in conn.execute("select name from sqlite_master where type='view'"):conn.execute('select * from "'+k+'" limit 0')
assert conn.execute('pragma quick_check').fetchone()==('ok',)
def run():
 for folder in ['records','assets']:os.mkdir(folder)
 for k in ('vault21','vault22'):os.symlink(root/k,k,target_is_directory=True)
 for n in 'brick_stars cloud_native near_motion pulsar_motion'.split():shutil.copy(root/'records'/(n+'.csv'),'records')
 roman();check();profiles();phase();groups();centers();tie();ramps();edge();ring();control();solve();chirp();radio()
 for name in (root/'names22').read_text().split():
  p=Path('records',name+'.csv');x=pd.read_csv(p);y=pd.read_csv(root/p)
  pd.testing.assert_frame_equal(x,y,check_dtype=False,atol=1.e-6,rtol=2.e-6)
  print('verified',name,len(x),flush=True)
try:
 with tempfile.TemporaryDirectory() as temp:os.chdir(temp);run()
finally:os.chdir(root)
