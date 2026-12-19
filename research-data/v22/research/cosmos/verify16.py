"""Offline tests of the stellar kinematics, aperture measurements and disk contrasts."""
import io,sqlite3
import pandas as pd,numpy as np
from pathlib import Path
import passes16,draws16,radial16,silhouette16,native16,stars16,map16
def equal(k,a):
 print(k,len(a),flush=True)
 t=pd.read_csv('records/'+k+'.csv')
 pd.testing.assert_frame_equal(t,pd.read_csv(io.StringIO(a.to_csv(index=False))),check_dtype=False,atol=1e-6,rtol=2e-6)
equal('flybys',passes16.compute());equal('flyby_errors',draws16.compute())
for d in [silhouette16.measure(),radial16.radial()]:
 for k,a in d.items():equal(k,a)
x=native16.from_sample()
for k,a in x.items():equal(k,a)
db=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for k,num in [('native_exposures',4656),('optical_history',1164),('encounters_3d',1826),('planet_encounters',0)]:
 n=db.execute('select count(*) from '+k).fetchone()[0]
 print(k,n,flush=True);assert n==num if num else n>=292
assert db.execute('pragma quick_check').fetchone()==('ok',)
print('Replayed new physical calculations and checked the linked database.')
