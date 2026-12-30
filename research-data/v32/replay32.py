"""Independent compact numerical replay, using the materialized measurements only.
Run from any directory. Python 3.12 and NumPy 2.x. No archive credentials or network.
"""
from pathlib import Path
import json,csv,math
import numpy as np
R=Path(__file__).resolve().parent
def data(n):
 p=R/n
 if not p.is_file() and n=='evidence32':p=R.parent/'cosmos'/'assets'/n
 return json.loads(p.read_text())
def rows(n):return list(csv.DictReader((R/n).open()))
d=data('evidence32');q=d['rays'];tiles=rows('tiles32.csv')
for k in d['flow'],d['shell'],d['depth']:assert k
for a in q[::2]:
 x,y=a['shift'];ang=a['ang']
 assert abs(x*math.cos(ang)+y*math.sin(ang)-a['rad'])<1.e-8
 dd,z,r=a['geom'][2:]
 assert abs(dd+math.hypot(z,r)-3400-(a['t']-1680)*.30660139)<1.e-7
 u=[v for v in tiles if int(v['start'])==a['start']and int(v['end'])==a['end']and int(v['sd'])==13]
 assert sum(float(v['emp'])>float(v['static']) for v in u)==a['wins'][0]
 corr=np.load(R/'correlations.npz')[str(a['start'])+'_'+str(a['end'])]
 ij=np.unravel_index(corr.argmax(),corr.shape)
 assert np.max(np.abs((np.array(ij)-16)*.08-[a['reg']['dy'],a['reg']['dx']]-a['shift']))<.043
err=np.linalg.norm(np.array(q[0]['shift'])*q[6]['days']/q[0]['days']-q[6]['shift'])
assert .016<err<.017
print('October to December vector transfer error',err)
# Finite-difference tilt via time-gradient of the exact optical path on a sheet
a=q[0];theta=a['theta'];D=3400;g,f,tilt=a['tilts'][0];d0,z,r=a['geom'][2:]
def delay(u,v):
 x=math.sin(theta+u)*math.cos(v);y=math.sin(v);w=math.cos(theta+u)*math.cos(v)
 t=(D-z+g*r)/(w+g*x+f*y)
 return t+math.sqrt((t*x)**2+(t*y)**2+(D-t*w)**2)-D
h=1.e-7
grad=np.array([delay(h,0)-delay(-h,0),delay(0,h)-delay(0,-h)])/(2*h)
assert np.max(abs(grad/(grad@grad)*.30660139*a['days']/365.25*206264.806-[a['rad'],a['perp']]))<.0001
print('Optical path gradient recovers both components. Conditional tilt',tilt)
# Midpoint integration of flat FLRW distance and lookback
for m in d['depth']['rows']:
 for key,H,om in [('base',70,.3),('alt',67.4,.315)]:
  dz=m['z_best']/10000;u=1+(np.arange(10000)+.5)*dz;v=dz/np.sqrt(om*u**3+1-om)
  assert abs(299792.458*v.sum()/H-m[key][1][1])<.0001
  assert abs((v/u).sum()*977.79222/H-m[key][0][1])<.0001
  for j,entry in enumerate(m[key][3:]):
   fg=d['depth']['rows'][1+2*j];beta=1-fg[key][1][1]/m[key][1][1]
   assert abs(entry[0]-4*np.pi*(entry[2]/299792.458)**2*beta*206264.806)<1.e-6
print('Four positions, both cosmologies and critical radii verified')
# Quantized PAWS spectra, peak chosen from the archived grid
S=np.load(R/'co32.npz')['kelvin100']*.01;gas=rows('gas32.csv');V=np.arange(120)*5-297.5
peak=np.array([float(a['peak'])for a in gas])
m=np.abs(V-peak[:,None])<=30
b=(S-np.median(S[:,abs(V)>195],1)[:,None])*m
vel=(b@V)/b.sum(1)
use=[i for i,r in enumerate(gas)if int(r['use'])and r['field']=='m']
assert len(use)==461 and abs(vel[675]+80.837)<.1
x,y=np.array([[float(gas[i][k])for i in use]for k in ['east','north']])
t=np.deg2rad(173);e=x-1.409;n=y-.929
a=e*np.sin(t)+n*np.cos(t);b=(e*np.cos(t)-n*np.sin(t))/np.cos(np.deg2rad(22))
C=np.c_[np.ones(len(a)),a/np.hypot(a,b)];z=vel[use]
def solve(C,z):
 beta=np.zeros(2)
 for _ in range(40):
  w=(1+((z-C@beta)/10)**2)**-.5
  beta=np.linalg.solve((C.T*w)@C,(C.T*w)@z)
 return beta
assert abs(solve(C,z)[1]-62.14)<.1
ang=(np.arctan2(e,n)*4/np.pi%8).astype(int);res=[];zero=[]
for i in range(8):
 test=ang==i;train=np.hypot(x[:,None]-x[test],y[:,None]-y[test]).min(1)>3
 h=solve(C[train],z[train]);res.extend(abs(z[test]-C[test]@h));zero.extend(abs(z[test]-np.median(z[train])))
assert abs(np.median(res)-14.52)<.15 and abs(np.median(zero)-56.99)<.15
print('Recomputed holdouts from 0.01 K spectra',np.median(res),np.median(zero),'km/s')
for q in d['shell']['scores']:
 t=[u for u in rows('shell.csv') if u['radius']=='9'and u['band']==q['band']]
 assert len(t)==12 and sum(float(u['rim'])>max(float(u['inside']),float(u['outside']))for u in t)==q['strong']
a=next(v for v in d['strict']if v['idx']==33)
assert abs(a['rel'][0]-np.median(a['rel'][1:])+.02019)<.00001
print('Rim controls and Roman PSF check passed')
