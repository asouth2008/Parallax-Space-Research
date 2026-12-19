"""Offline science checks after database.py, run from cosmos."""
import sqlite3,io
from pathlib import Path
import pandas as pd,numpy as np
import depth18,anchor18,transits18,history18,ring18,poster18
def equal(k,t):
 a=pd.read_csv('records/'+k+'.csv')
 pd.testing.assert_frame_equal(a,pd.read_csv(io.StringIO(t.to_csv(index=False))),check_dtype=False,atol=1e-6,rtol=2e-6)
 print('ok',k,len(a),flush=True)
b=depth18.rocks();equal('rock_light',b);equal('rock_checks',anchor18.check(b))
d,s,_=transits18.solve();equal('target_test',d);equal('target_summary',s)
u,m,_=history18.analyze();equal('ps_ring_checks',u);equal('ps_inputs',m)
for k,t in zip(['ring_cells','ring_rotations','ring_velocity','ring_spectra'],ring18.core()):equal(k,t)
equal('ring_sources',poster18.manifest())
db=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for k,n in [('light_layers',9072),('light_orbits',2810),('transit_quarters',90),('inner_disk',192)]:
 v=db.execute('select count(*) from '+k).fetchone()[0];print(k,v,flush=True);assert v==n
assert db.execute('pragma quick_check').fetchone()==('ok',)
print('Science checks passed.')
