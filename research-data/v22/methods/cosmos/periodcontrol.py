from pathlib import Path
import pandas as pd,numpy as np
from scipy.optimize import minimize_scalar
from astropy.coordinates import SkyCoord,EarthLocation
from astropy.time import Time
from astropy.utils import iers
import astropy.units as u
iers.conf.auto_download=False
pr=pd.read_csv('records/period_samples.csv')
t=pd.read_csv('records/tracked.csv').set_index('target')
o=Path('planets/ogle_ecl.dat').read_text().split()
rows=[]
for (target,p),d in pr[pr.stage=='all'].groupby(['target','period_hr']):
 d=d.reset_index(drop=True);a=t.loc[target];x=d.hours.values;y=d.measured.values
 n=6 if p>10 else 3
 times=Time(d.utc.values.astype(str),format='isot',scale='utc',location=EarthLocation.from_geocentric(0,0,0,u.m))
 tdb=times.tdb+times.light_travel_time(SkyCoord(a.ra_deg,a.dec_deg,unit='deg'))
 bc=(tdb-tdb[0]).to_value(u.h)
 for k in ['UTC','Earth_proxy']+sorted(set(d.utc.str[:10])):
  m=d.utc.str[:10].values!=k;xx=(bc if k=='Earth_proxy' else x)[m];yy=y[m]
  def loss(pp):
   arg=2*np.pi*xx[:,None]*np.arange(1,n+1)/pp
   A=np.c_[np.ones(len(xx)),np.cos(arg),np.sin(arg)]
   return np.mean((A@np.linalg.lstsq(A,yy,rcond=None)[0]-yy)**2)**.5
  u0=minimize_scalar(loss,method='bounded',bounds=(p*.999,p*1.001),options={'xatol':1e-10})
  ext=float(o[3])*24 if target==13603 else None
  rows.append([target,n,k,m.sum(),u0.x,u0.fun,ext,(u0.x*(2 if n==3 else 1)-ext)*3600 if ext else None])
r=pd.DataFrame(rows,columns='target harmonics timing_or_date_removed count trial_hr rms ogle_orbit_hr equivalent_difference_s'.split())
r.to_csv('records/period_sensitivity.csv',index=False)
print(r[r.timing_or_date_removed.isin(['UTC','Earth_proxy'])].to_string(index=False))
print(r.groupby(['target','harmonics']).trial_hr.agg(['min','max']))
