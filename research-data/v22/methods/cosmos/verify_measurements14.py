"""Offline replay of Roman pixel statistics, gas links, sky shifts, fits and site geometry."""
from connect14 import *
from foreground14 import compute
import linecheck14
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
import sqlite3
def test(k,x):
 y=pd.read_csv(R/(k+'.csv'),dtype={'source_id':str})
 pd.testing.assert_frame_equal(x.reset_index(drop=True),y,check_dtype=False,atol=1e-7,rtol=1e-6)
 print('Verified',k,len(y),flush=True)
def main():
 for name,*_ in table('jupiter_sites').values:
  f=table('jupiter_sites').query('site==@name').iloc[0]
  a=(P/(name+'.txt')).read_text().split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
  assert len(a)==181
  c=table('site_tracks').query('site==@name')
  j=table('sky_passages').query('body=="Jupiter"').iloc[0]
  xy=np.array([l.split(',')[3:5] for l in a],float)
  xy=(xy-[j.ra,j.dec])*[3600*np.cos(np.radians(j.dec)),3600]
  assert np.allclose(xy,c[['east','north']],atol=1e-6)
  cs=CubicSpline(np.arange(181),xy)
  res=minimize_scalar(lambda m:np.linalg.norm(cs(m)),bounds=(0,180),method='bounded')
  assert abs(f.separation-res.fun)<1e-5 and abs(f.closest-res.x)<.001
  assert f.dark_minutes==((c.altitude>0)&(c.solar< -18)&c.minute.between(f.in_polar,f.out_polar)).sum()
 for fun in [wings,gas,compare,compute,lambda:linecheck14.run()[0]]:
  for k,a in fun().items():test(k,a)
 db=sqlite3.connect('sky.sqlite')
 for name,n in [('dust_and_gas',288),('sn_epoch',108),('velocity_audit',4488),('jupiter_local',1810)]:
  assert db.execute('SELECT COUNT(*) FROM '+name).fetchone()==(n,)
 assert db.execute('SELECT SOURCE_ID FROM velocity_audit ORDER BY abs(deltaN) DESC LIMIT 1').fetchone()==('NGC1433_462',)
 print('Local observations, gas, spectrum and Roman checks passed.')
if __name__=='__main__':main()
