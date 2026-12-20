"""Published J1331 model reconstruction and an independent HST image diagnostic."""
from gas30 import *
from scipy.optimize import root
from astropy.cosmology import WMAP5,Planck18
from astropy import units as U,constants as C
import math
Z=.113;S=.254
xy=(np.array([[12.1,16.6],[-8.5,-10.4],[21.7,-.5],[-3.3,19.2]])-.5)*.05
def EN(t=5):
 a=np.deg2rad(t);s=np.sin(a);c=np.cos(a)
 return xy@np.array([[-s,c],[c,s]])
def extract():
 # Figure 1d vector symbol centers. Keep slit coordinate in the published convention.
 import fitz
 doc=fitz.open(R/'trick.pdf');g=doc[2].get_drawings()
 v={}
 for typ,col,base,fac in [('V',(1.,0.,0.),388.95,100/13.517),('sigma',(.19604499638080597,.8046879768371582,.19604499638080597),484.90,50/12.435),('rms',(0.,0.,1.),547.09+140*11.306/20,20/11.306)]:
  a=[q['rect'] for q in g if q['color']==col and q['rect'].x0>330]
  dots=np.array([[(p.x0+p.x1)/2,(p.y0+p.y1)/2]for p in a[:16]])
  if typ=='V':v['R']=(dots[:,0]-438.89)/(23.82/2.6)
  v[typ]=(base-dots[:,1])*fac
  v['d'+typ]=np.array([min((p for p in a[16:] if p.width<.01 and p.height>1),key=lambda p:abs(p.x0-x)).height*fac/2 for x in dots[:,0]])
 rows=[dict(zip(v,map(float,k))) for k in np.array(list(v.values())).T.round(2)]
 print('rms closure',max(abs(np.hypot(v['V'],v['sigma'])-v['rms'])))
 table('slit.csv',rows)
 images=[];centers=[]
 for p in sorted(R.glob('hst*.meta')):
  b=gaussian_filter(webb(p,.01,240),4)
  y,x=np.unravel_index(b.argmax(),b.shape);b=b[y-200:y+201,x-200:x+201]
  centers.append([(240-x)/100,(240-y)/100]);images.append(b)
 print('centers',centers)
 save(pic(images[::-1],410),'lens')
 # Elliptical profile. Smooth angular gradients with low Fourier modes.
 j,i=np.mgrid[-200:201,-200:201];e=-i/100;n=-j/100
 a=np.deg2rad(42.90);u=e*np.sin(a)+n*np.cos(a);v=e*np.cos(a)-n*np.sin(a)
 x=images[0]
 records=[]
 for q in [.66,.58,.76]:
  r=np.hypot(u,v/q);theta=np.arctan2(v/q,u)
  h=np.linspace(.01,3.7,240);s=np.linspace(0,2*np.pi,180,endpoint=False)
  m=h[:,None]*np.cos(s);l=q*h[:,None]*np.sin(s)
  f=map_coordinates(x,[200-100*(m*np.cos(a)-l*np.sin(a)),200-100*(m*np.sin(a)+l*np.cos(a))],order=1,mode='nearest')
  D=np.array([np.ones(len(s)),np.sin(s),np.cos(s),np.sin(2*s),np.cos(2*s)])
  A=f@np.linalg.pinv(D);g=x-sum(np.interp(r,h,aa)*d for aa,d in zip(A.T,[1,np.sin(theta),np.cos(theta),np.sin(2*theta),np.cos(2*theta)]))
  if q==.66:
   raw=np.clip(.20+g*695,0,1);raw[np.hypot(e,n)<.35]=.07
   save(Image.fromarray((255*np.stack([raw**1.5,raw,raw**.66],-1)).astype('uint8')),'blue')
  for angle in [5,2,8]:
   for k,(ee,nn) in enumerate(EN(angle)):
    def ap(t):
     dx=e-ee*np.cos(t)+nn*np.sin(t);dy=n-nn*np.cos(t)-ee*np.sin(t)
     return np.mean(g[np.hypot(dx,dy)<.12])
    vals=[ap(t) for t in np.arange(1,24)*np.pi/12];v0=ap(0)
    records.append(dict(image='ABCD'[k],q=q,angle=angle,east=round(ee,5),north=round(nn,5),residual=round(v0,8),rank=1+sum(v>v0 for v in vals)))
 print(records[:4]);table('apertures.csv',records)
def model(x,roundonly=False):
 a,b=x;t=math.atan2(b,a);c=math.cos;s=math.sin
 f=.907;d=0
 if not roundonly:
  for m,u,v in [(2,.012,-.057),(3,-.0001,-.0002)]:
   f+=u*c(m*t)+v*s(m*t);d+=m*(-u*s(m*t)+v*c(m*t))
 return np.array([a-f*c(t)+d*s(t),b-f*s(t)-d*c(t)]),f*math.hypot(a,b)
def solve():
 src=np.array([.095,.107]);rows=[]
 for l,t in enumerate(xy):
  z=root(lambda x:model(x)[0]-src,t)
  assert z.success and np.linalg.norm(z.x-t)<.066
  b,_=model(t);c,_=model(t,True);p=model(z.x)[1]
  rows.append(dict(image='ABCD'[l],x=t[0],y=t[1],radius=np.linalg.norm(t),betaX=b[0],betaY=b[1],circularX=c[0],circularY=c[1],fitX=z.x[0],fitY=z.x[1],fermat=.5*sum((z.x-src)**2)-p))
 A=np.array([model(t)[0] for t in xy]);B=np.array([model(t,True)[0] for t in xy])
 scatter=lambda b:float(np.sqrt(np.mean(np.sum((b-b.mean(0))**2,axis=1))))
 summary=dict(rms=scatter(A),circular=scatter(B),epochs=[])
 for cosmo in [WMAP5,Planck18]:
  d=cosmo.angular_diameter_distance(Z);s=cosmo.angular_diameter_distance(S);ds=cosmo.angular_diameter_distance_z1z2(Z,S)
  scale=(.91/206264.806)**2*d*s/ds
  mass=(scale*C.c**2/(4*C.G)).to_value('solMass')/1e10
  t=((1+Z)*scale/.91**2/C.c).to_value('day')
  for row in rows:row[cosmo.name]=t*(row['fermat']-min(r['fermat'] for r in rows))
  summary['epochs'].append(dict(model=cosmo.name,mass=mass,D=d.value,delayScale=t,**{k:[cosmo.lookback_time(y).value,cosmo.comoving_distance(y).value] for k,y in [('lens',Z),('source',S)]}))
 # Table 3 circular aperture, I light in published physical scale
 tot=0
 for I,s,q in [(20768,.051,1),(3161.2,.178,.76),(1588.2,.503,.58),(502.25,1.18,.56),(136.51,3.891,.57)]:
  t=np.arange(10000)*np.pi/5000;f=np.cos(t)**2+(np.sin(t)/q)**2
  tot+=2*np.pi*I*(s*2006)**2*np.mean((1-np.exp(-.5*f*(.91/s)**2))/f)
 summary.update(light=tot/1e10,images=rows)
 print(tot,summary['epochs'],scatter(A),scatter(B),[v['WMAP5'] for v in rows])
 table('rays.csv',rows);dump('lens.json',summary)
if __name__=='__main__':
 if '--extract' in sys.argv:extract()
 solve()
