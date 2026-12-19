"""Rebuild and verify the new data entirely from archived numeric inputs."""
from pathlib import Path
from brick21 import brick
from blend21 import blend
from join21 import detail
from scale21 import pulses,ortho,bao,visitors
import sqlite3,tempfile,os,shutil,pandas as pd
root=Path.cwd()
conn=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for name,n in dict(time_atlas=10842,brick_check=6,pulsar_sky=156,satellite_test=32,wfi_models=12,ruler_clocks=604,visitor_sky=18).items():
 assert conn.execute('select count(*) from '+name).fetchone()[0]==n
for k, in conn.execute("select name from sqlite_master where type='view'"):conn.execute('select * from "'+k+'" limit 0')
assert conn.execute('pragma quick_check').fetchone()==('ok',)
def run():
 for folder in ['vault20','records','assets']:os.mkdir(folder)
 os.symlink(root/'vault21','vault21',target_is_directory=True)
 for n in ['locations.csv','native.npz']:shutil.copy(root/'vault20'/n,'vault20')
 for n in 'lvdb cloud_stars cloud_native wfi_native m31_inputs des_duration'.split():shutil.copy(root/'records'/(n+'.csv'),'records')
 brick();blend();detail();pulses();ortho();bao();visitors()
 for name in (root/'names21').read_text().split():
  p=Path('records',name+'.csv');x=pd.read_csv(p);y=pd.read_csv(root/p)
  pd.testing.assert_frame_equal(x,y,check_dtype=False,atol=1.e-6,rtol=2.e-6)
  print('verified',name,len(x),flush=True)
try:
 with tempfile.TemporaryDirectory() as temp:os.chdir(temp);run()
finally:os.chdir(root)
