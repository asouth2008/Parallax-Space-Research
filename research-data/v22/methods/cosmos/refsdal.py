import pandas as pd, numpy as np, json,io
from pathlib import Path
from astropy.coordinates import SkyCoord
from astropy.time import Time
from scipy.interpolate import BSpline
from scipy.optimize import minimize_scalar
lines=[r for r in Path('sky/refdata').read_text().splitlines() if r and not r.startswith('#')]
def parse(v,n):return pd.read_csv(io.StringIO('\n'.join([v[0]]+v[3:3+n])),sep='\t')
d=parse(lines,5);lc=parse(lines[8:],805)
coords=SkyCoord(d.RAJ2000.tolist(),d.DEJ2000.tolist(),unit=('hourangle','deg'))
d['RA']=coords.ra.deg;d['Dec']=coords.dec.deg;d['sep_S1']=coords.separation(coords[0]).arcsec
d.to_csv('records/refsdal_images.csv',index=False)
print(d[['Obj','RA','Dec','sep_S1']]);print(lc.groupby(['Obj','Filt']).size())
lc['utc']=Time(lc.MJD.to_numpy(),format='mjd').isot
lc.to_csv('records/refsdal_flux.csv',index=False)
assert len(lc)==805 and lc.e_Flux.min()>0
# Fit both image streams together with fixed knot positions and fixed membership.
def cost(filt,lag,step,origin):
 a=lc[(lc.Filt==filt)&(((lc.Obj=='S1')&(lc.MJD>56975)&(lc.MJD<57450))|((lc.Obj=='SX')&(lc.MJD>57300)))]
 x=a.MJD.values-57000;isx=(a.Obj=='SX').values
 x=x-lag*isx;w=1/a.e_Flux.values;y=w*a.Flux.values
 k=np.arange(-500+origin,1050,step)
 b=BSpline.design_matrix(x,k,3).toarray()*w[:,None]
 def chi(m):
  h=b*np.where(isx,m,1.)[:,None];res=y-h@np.linalg.lstsq(h,y,rcond=1e-10)[0]
  return res@res
 m=minimize_scalar(chi,bounds=(.08,.7),method='bounded',options={'xatol':.0001})
 return m.fun,m.x,len(a)
rows=[]
for step in [55,70,85,100]:
 for origin in [0,step/2]:
  for lag in range(300,451):
   fs=[cost(filt,lag,step,origin) for filt in ['F125W','F160W']]
   rows.append([step,origin,lag,*fs[0],*fs[1],sum(f[0] for f in fs)])
s=pd.DataFrame(rows,columns='step phase lag chi125 ratio125 n125 chi160 ratio160 n160 score'.split())
s.to_csv('records/refsdal_delays.csv',index=False)
s['delta']=s.score-s.groupby(['step','phase']).score.transform('min')
opt=s.loc[s.groupby(['step','phase']).score.idxmin()]
print(opt.round(3).to_string(index=False))
v=s.groupby('lag').delta.median();print(v.nsmallest(10));print(v.loc[376]);print('minimum',v.idxmin())
v.to_csv('records/refsdal_profile.csv')
