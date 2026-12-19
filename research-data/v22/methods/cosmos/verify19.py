"""Replay the image and catalog calculations in a temporary folder, offline."""
from pathlib import Path
import sqlite3,tempfile,os,shutil
import pandas as pd,numpy as np
import nucleus19,cloud19,local19,gravity19,testcloud19,finish19
from tracks19 import A
root=Path.cwd()
assert len(A)==29
db=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for k,n in [('sky_and_center',9074),('cloud_watch',718),('planetary_apsides',1846),('band_light',524),('nucleus_evidence',909)]:
 assert db.execute('select count(*) from '+k).fetchone()[0]==n
for view, in db.execute("select name from sqlite_master where type='view'"):db.execute('select * from "'+view+'" limit 0')
assert db.execute('pragma quick_check').fetchone()==('ok',)
def replay():
 os.mkdir('assets');os.mkdir('records');shutil.copytree(root/'vault19','vault19')
 for k in ('assets/elements','assets/depth18','records/JADES.csv','records/deep.csv','records/planets.csv','records/native_positions.csv','records/cloud_native.csv'):shutil.copy(root/k,k)
 nucleus19.nucleus();cloud19.cloud();testcloud19.check();local19.locate();finish19.closeups()
 gravity19.orbits();gravity19.spectra();gravity19.fields()
 for p in Path('records').glob('*.csv'):
  if p.stem in ['JADES','deep','planets','native_positions','cloud_native']:continue
  pd.testing.assert_frame_equal(pd.read_csv(p),pd.read_csv(root/p),check_dtype=False,atol=1e-6,rtol=2e-6)
  print('recovered',p)
 d=pd.read_csv('records/cloud_controls.csv').pivot(index='id',columns='comparison',values='mag')
 assert list(d[(d.count(axis=1)>=4)&((d.min(axis=1)>.1)|(d.max(axis=1)<-.1))].index)==[174,309,688]
 z=np.load('vault19/native.npz');a=pd.read_csv('records/cloud_native.csv');s=pd.read_csv('records/cloud_stars.csv').set_index('id')
 use=s[s['repeat']];pos=use[['x','y']].values
 for row in pd.read_csv('records/native_positions.csv').itertuples():
  p=z[row.layer+'_'+str(row.id)]
  n=row.halfsize;u,v=np.mgrid[-n:n+1,-n:n+1]
  dist=np.hypot(u+round(row.y)-row.y,v+round(row.x)-row.x)*row.step
  for r in a[(a.id==row.id)&(a.layer==row.layer)].itertuples():
   flux=np.sum((p-np.median(p[(dist>.31)&(dist<.49)]))*np.clip((r.arcsec-dist)/row.step+.5,0,1))
   assert np.isclose(flux,r.flux,rtol=1e-5)
 for rad in [.14,.19]:
  b=a[a.arcsec==rad].pivot(index='id',columns='layer',values='flux').loc[use.index]
  nn=np.argsort(np.linalg.norm(pos[:,None,:]-pos[None,:,:],axis=2),axis=1)[:,1:41]
  for k in ['b480a','b480b','b212a','b212b']:
   q=-2.5*np.log10(b[k]/b[k[:4]]).values
   np.testing.assert_allclose(q-np.nanmedian(q[nn],axis=1),a[(a.arcsec==rad)&(a.layer==k)].set_index('id').loc[use.index].delta_mag,atol=1e-7)
try:
 with tempfile.TemporaryDirectory() as tmp:
  os.chdir(tmp);replay()
finally:os.chdir(root)
print('Checks complete')
