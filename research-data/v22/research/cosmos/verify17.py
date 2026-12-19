"""Run from cosmos, after database.py. No Internet needed."""
from pathlib import Path
import sqlite3,io,numpy as np,pandas as pd
import gravity17,gas17,bridge17,fold17
def equal(k,t):
 s=pd.read_csv('records/'+k+'.csv')
 pd.testing.assert_frame_equal(s,pd.read_csv(io.StringIO(t.to_csv(index=False))),check_dtype=False,atol=1e-6,rtol=2e-6)
 print('ok',k,len(s),flush=True)
import history17
equal('cluster_history',history17.lookup())
o=gravity17.solve();equal('flyby_tides',o)
assert (o.rv_span>abs(o.shift_au)).all()
t,u=gas17.analyze(gas17.images(),np.load('vault17/wfi.npz'))
equal('bar_profiles',t);equal('bar_peaks',u);equal('bar_summary',gas17.summarize(u))
for k,t in zip(['cluster_events','cluster_phase','cluster_signal'],fold17.fold()):equal(k,t)
q,t,c=bridge17.join();equal('cluster_blends',q);equal('cluster_relative',t)
assert len(bridge17.render())==3
db=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for k,num in [('encounter_dynamics',1826),('orion_layers',11),('host_fields',21)]:
 n=db.execute('select count(*) from '+k).fetchone()[0]
 print(k,n,flush=True);assert n==num
assert db.execute('pragma quick_check').fetchone()==('ok',)
print('All checks passed.')
