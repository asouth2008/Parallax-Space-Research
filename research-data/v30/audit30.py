"""Independent replay with no atlas engine, MAST or SciPy. Python and NumPy only."""
import csv,math
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
def read(n):
 return list(csv.DictReader((D/(n+'.csv')).open()))
def data(rows,n):return np.array([float(q[n]) for q in rows])
a=np.load(D/'samples.npz')['sky'].T.astype(float)
x,y,p,g,z,o,h,f,t,u,v=a.T[:11];r=np.hypot(x,y);c=f-.22*t
idx=(np.min([o,h,c,u,v],0)>0)&(p>=.8);idx[-1]=False
assert idx.sum()==675
sector=np.floor(np.degrees(np.arctan2(y,x))%360/45)
b=read('sightlines');q=np.r_[np.where(idx)[0],len(x)-1]
assert np.all(data(b,'sector')==sector[q])
L=np.log(r);A=np.array([L**0,L,L**2,np.log(c),np.log(h/o)]).T
for j,k in [(4,'webb'),(5,'both')]:
 pred=0*r
 for n in range(8):
  test=q[sector[q]==n]
  keep=idx&(sector!=n)
  for i in test:keep&=((x-x[i])**2+(y-y[i])**2>=9)
  G=A[keep,:j];pred[test]=A[test,:j]@np.linalg.solve(G.T@G,G.T@np.log(g[keep]))
 assert np.max(abs(np.exp(pred[q])-data(b,'pred_'+k)))<.000006
 e=(pred-np.log(g))**2
 drop=[np.sqrt(e[idx&(sector!=i)].mean()) for i in range(8)]
 print(k,'rmse',np.sqrt(e[idx].mean()),'marker',np.exp(pred[-1]),'omit one scoring block',min(drop),max(drop))
 if j==4:w=e
 else:
  d=[1-np.sqrt(e[idx&(sector!=i)].sum()/w[idx&(sector!=i)].sum()) for i in range(8)]
  print('relative reductions',np.round(d,5))
res=np.log(data(b,'co')/data(b,'pred_both'))
heat=data(b,'f2100')/data(b,'webb')
print('fraction lower',np.mean(res[:-1]<res[-1]),'heat proxy',heat[-1],np.median(heat[:-1]))
sl=read('slit')
assert max(abs(np.hypot(data(sl,'V'),data(sl,'sigma'))-data(sl,'rms')))<.15
for i,j in [(10,6),(12,4)]:
 V,dV=data(sl,'V'),data(sl,'dV')
 print('folded velocity',.5*(V[i]-V[j]),.5*np.hypot(dV[i],dV[j]))
rays=read('rays')
def F(x,y):
 t=np.arctan2(y,x)
 return np.hypot(x,y)*(.907+.012*np.cos(2*t)-.057*np.sin(2*t)-.0001*np.cos(3*t)-.0002*np.sin(3*t))
for k in ['','fit']:
 x,y=[data(rays,k+c) for c in ('XY' if k else 'xy')];h=1.e-6
 u=x-(F(x+h,y)-F(x-h,y))/(2*h);v=y-(F(x,y+h)-F(x,y-h))/(2*h)
 if k:
  assert np.max(np.hypot(u-.095,v-.107))<1.e-7
  # Stationary points in a degree-one potential. Fermat differences = -0.5 delta r^2.
  a=-.5*(x*x+y*y)
  assert np.allclose((a-min(a))*24.402204005,data(rays,'WMAP5'))
 else:
  assert max(np.hypot(data(rays,'betaX')-u,data(rays,'betaY')-v))<1.e-7
  print('rms backprojection',np.sqrt(np.var(u)+np.var(v)))
assert len([v for v in read('coverage') if v['in29']=='1'])==190
print('Independent v30 checks OK')
