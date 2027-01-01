"""Offline, independent reduction of the archived numerical evidence. Requires NumPy only."""
import json,csv,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parent
read=lambda k:list(csv.DictReader((R/(k+'.csv')).open()))
def check(v,w,tol=1e-7):
 assert np.allclose(v,w,atol=tol,rtol=tol),(v,w)
q=json.load(open(R/'quad.json'))
for m in q['models']:
 g=m['slope'];p=q['rows'][5:10]if m['set']=='356'else q['rows'][:5]
 k=['wH','nH'] if m['set']=='GH'else ['west','north']
 u=np.array([[v[j]for j in k] for v in p])
 x,y=(u[:4]-u[-1]).T;r=np.hypot(x,y)
 # Eliminate the common source position analytically before solving for the lens.
 v=np.stack([np.array([x,y])*r**(1-g),[x,-y],[y,x]],0)
 A=(v-v.mean(-1,keepdims=True)).reshape(3,8)
 t=np.array([x-x.mean(),y-y.mean()]).ravel()
 b=np.linalg.solve(A@A.T,A@t)
 a,d,e=b
 src=np.array([x,y])-np.einsum('i,ijk->jk',b,v)
 f=.5*((x-src[0].mean())**2+(y-src[1].mean())**2)-a*r**(3-g)/(3-g)-.5*d*(x*x-y*y)-e*x*y
 def D(z):
  # Midpoint quadrature, Mpc
  step=z/20000
  return 299792.458/70*step*np.sum(1/np.sqrt(.3*(1+(np.arange(20000)+.5)*step)**3+.7))
 l,s=D(.678),D(2.357);clk=l*s/(s-l)*3.08567758149e19/299792.458*(np.pi/648000)**2/86400
 check((f-f[0])*clk,m['days']);check(a**(1/(g-1)),m['theta'])
 check(np.std(src,axis=1)@np.std(src,axis=1),m['rms']**2)
print('9 image-only models and arrival clocks')
for b in [0,6,8]:
 t=[x for x in read('rim')if int(x['beam'])==b]
 for k in ['Xsoft','L','C','Ha','M77','M21']:
  u=[float(x[k])for x in t];assert max(u)==u[0]if k not in ('M77','M21')else max(u)>u[0]
  r=next(v for v in json.load(open(R/'rim.json'))['summary']if v['beam']==b and v['band']==k)
  check(r['rank'],1+sum(x>=u[0]for x in u[1:]));check(r['median'],np.median(u[1:]))
s=json.load(open(R/'session.json'))['top'];t=read('series')
col=lambda k:np.array([float(x[k])for x in t])
a,b,c=s['coef'];phi=2*np.pi*col('h')/s['period'];m=a+b*np.cos(phi)+c*np.sin(phi)
check(m,col('prediction'))
for k,v in [('v','test'),('small','aper2'),('large','aper4')]:
 y=col(k);ok=np.isfinite(y)&(col('h')>=24);assert ok.sum()==111
 check(1-np.sum((y[ok]-m[ok])**2)/np.sum((y[ok]-1)**2),s[v])
print('M33 ranks and all three Roman forecast errors')
d=json.load(open(R/'dragon.json'))
for v in d['rows'][:2]:assert abs(v['score200_15'])>20 and abs(v['score200_24'])<2
for k in ('m','n'):
 for j in (0,1):
  for a in (.25,.5):
   q=[x for x in read('stress')if x['field']==k and int(x['growth'])==j and float(x['weight'])==a]
   assert min(float(r['low']) for r in q if r['name']=='thermal')>max(float(r['high'])for r in q if r['name']!='thermal')
assert len(read('f129'))==254 and all(r['rights']=='EXCLUSIVE_ACCESS'for r in read('status'))
print('Dragon scale sensitivity, M51 block intervals and independent data gates')

x=json.load(open(R/'swap.json'))
assert x['matches']==0 and min(float(r['nearest'])for r in read('swap'))>.75
q=np.asarray(x['raw']);r=json.load(open(R.parent/'v32/south.json'))
check(q/np.median(q)/r['zero'],r['worst'][2:])
check([r['ra']-r['worst'][1]*.08/3600/np.cos(np.deg2rad(r['dec'])),r['dec']-r['worst'][0]*.08/3600],[x['ra'],x['dec']])
print('Corrected F129 aperture, prior pixel order and catalog separation')
