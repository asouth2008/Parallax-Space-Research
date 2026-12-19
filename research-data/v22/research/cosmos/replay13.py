from pathlib import Path
import numpy as np,pandas as pd,hashlib,sys
from astropy.io import fits
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
V=Path('vault13');R=Path('records')
def replay():
 y,x=np.mgrid[-22:23,-22:23];d=np.hypot(y,x)*.1109258541781076;mask=(d<=.65)|((d>=1.4)&(d<=2.2))
 if '--capture' in sys.argv:
  np.savez(V/'aperture13.npz',**{str(i):np.load(V/('profiles%d.npy'%i))[:,:,mask] for i in [10,14]})
 p=np.load(V/'aperture13.npz');t=pd.read_csv(R/'spiral_compare.csv')
 for f in [10,14]:
  sample=t[t.fwhm==f/10]
  for j,k in enumerate(['f770w','f1000w','f1130w','f2100w']):
   for name,z in [('in',d[mask]<=.65),('out',d[mask]>=1.4)]:
    np.testing.assert_allclose(p[str(f)][:,j,z].mean(1),sample[name+k],rtol=3e-6)
 print('Replayed 2304 MIRI measurements')
 p=np.load(V/'detector.npz')
 for _,r in pd.read_csv(R/'detector_products.csv').iterrows():
  k=str(r.frame)+'_'+str(r.j)+'_'
  assert p[k+'dq'][10,10]==r.dq and np.isclose(p[k+'data'][10,10],r.signal)
 d=pd.read_csv(R/'detector_matches.csv').groupby(['frame','X','Y']).max().reset_index()
 for _,r in pd.read_csv(R/'dq_check.csv').iterrows():
  m=d[d.frame==r.visit];n=d[d.frame==r.visit+1];assert len(m)==len(n)==r.n
  assert np.sum(m[r.criterion].values & n[r.criterion].values)==r.both
 print('Verified all eight detector centers and ten controls')
 for _,r in pd.read_csv(R/'cross_sources.csv').iterrows():
  assert hashlib.file_digest((V/r.file).open('rb'),'sha256').hexdigest()==r.sha256
 for _,r in pd.read_csv(R/'qso_reductions.csv').iterrows():
  with fits.open(V/r.file) as f:
   assert f[2].data['class'][0]=='QSO' and np.isclose(f[2].data['z'][0],r.pipeline_z)
 t=pd.read_csv(R/'horizons_jupiter.csv')
 u=CubicSpline(np.arange(len(t)),t[['east','north']].values)
 v=minimize_scalar(lambda m:np.linalg.norm(u(m)),bounds=(0,len(t)-1),method='bounded')
 a=pd.read_csv(R/'jupiter_bounds.csv').iloc[0]
 assert abs(v.fun-a.sep)<1e-6 and abs(v.x-a.closest_min)<1e-4
 print('Verified quasar reductions and Jupiter minimum')
if __name__=='__main__':replay()
