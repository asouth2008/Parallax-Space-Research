"""PAWS native cube, 1.5 arcsec registered spectra. Use header-relative velocities."""
from fields31 import *
from scipy.optimize import least_squares
import gzip
def cube():
 p=R/'paws-cube.gz'
 with fits.open(p)as h:
  v=h[0].data[0];hd=h[0].header.copy()
  for k in list(hd):
   if k[-1:]in('4','3'):del hd[k]
  hd['NAXIS']=2;w=WCS(hd);print('cube',v.shape,np.isfinite(v).mean(),hd['BUNIT'])
 return v,w
def sample(v,w,E,N,width):
 x,y=w.world_to_pixel_values(202.469+E/(3600*np.cos(np.deg2rad(47.195))),47.195+N/3600)
 t=np.deg2rad(73);u,q=np.mgrid[-9:10,-9:10]
 out=[]
 for a,b in zip(x,y):
  m,n=round(a),round(b);xx,yy=(q+m-a)*-.30,(u+n-b)*.30
  k=xx*np.sin(t)+yy*np.cos(t);l=xx*np.cos(t)-yy*np.sin(t)
  weight=np.exp(-4*np.log(2)*(k*k/(width**2-1.16**2)+l*l/(width**2-.97**2)))
  out.append(np.nansum(v[:,n-9:n+10,m-9:m+10]*weight,axis=(1,2))/weight.sum())
 return np.array(out)
vel=np.arange(-297.5,300,5)
def profile(S,span=30):
 side=abs(vel)>195;b=np.nanmedian(S[:,side],1);s=S-b[:,None];noise=np.median(abs(s[:,side]),1)*1.4826
 t=gf(s,[0,.92]);peak=vel[np.argmax(t*(abs(vel)<170),1)];sn=t.max(1)/noise
 m=np.abs(vel-peak[:,None])<=span
 iq=(s*m).sum(1);cent=(s*vel*m).sum(1)/iq
 width=np.sqrt((s*(vel-cent[:,None])**2*m).sum(1)/iq)
 return cent,peak,sn,width,noise,iq*5
def extract():
 V,w=cube()
 for k in 'mn':
  a=np.genfromtxt(B/('v31/'+k+'line.csv'),delimiter=',',names=True)
  E,N=np.r_[a['east'],-4.8],np.r_[a['north'],22.8];s=sample(V,w,E,N,1.5)
  z,peak,sn,sig,noise,integ=profile(s)
  print(k,'marker',z[-1],peak[-1],sn[-1],sig[-1],noise[-1],integ[-1])
  print('grid',np.nanpercentile(z,[.5,10,50,90,99.5]),np.nanpercentile(sn,[10,50,90]),np.nanmedian(noise),np.nanmedian(integ[:-1]/a['co']))
  e=E-1.409;n=N-.929
  print('north rms south',np.nanmedian(z[n>6]),np.nanmedian(z[n<-6]))
  np.savez(R/('velocity'+k+'.npz'),T=s,x=E,y=N)
if __name__=='__main__':extract()
