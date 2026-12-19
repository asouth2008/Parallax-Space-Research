from lenscodec18 import restore
restore()
import numpy as np,pandas as pd,os,sys,json
from astropy.io import fits
from astropy.wcs import WCS
from astropy.cosmology import FlatLambdaCDM
from astropy.constants import c
from astropy import units as u
from scipy.ndimage import map_coordinates
from pathlib import Path
cos=FlatLambdaCDM(H0=70,Om0=.3)
zL=.308
d=pd.read_csv('lens/images.csv',dtype={'MUL':str})
def fil(team,k):return 'raw/'+team+'_'+k+'.fits'
def sample(team,key,ra,dec):
 a,h=fits.getdata(fil(team,key),header=True)
 x,y=WCS(h).celestial.all_world2pix(ra,dec,0)
 return map_coordinates(a.astype('=f4'),[y,x],order=1,cval=np.nan).astype(float)
ra,dec=d.RAJ2000.values,d.DEJ2000.values
h=fits.getheader(fil('cats','kappa'))
w=WCS(h);x,y=w.all_world2pix(ra,dec,0)
p=(np.c_[x,y]-w.wcs.crpix+1)*abs(h['CDELT1']*3600)
def factor(z):return cos.angular_diameter_distance_z1z2(zL,z).value/cos.angular_diameter_distance(z).value
def rms(a):return np.sqrt(np.mean(np.sum((a-np.mean(a,axis=0))**2,axis=1)))
def trial(team):
 alpha=np.c_[sample(team,'x-arcsec-deflect',ra,dec),sample(team,'y-arcsec-deflect',ra,dec)]
 print(team,len(alpha),np.isfinite(alpha).all(1).sum(),np.round(alpha[:3],3),np.round(p[:3],3))
 for sign in ([1,1],[-1,1],[1,-1],[-1,-1]):
  out=[]
  for g,t in d[d.zspec>zL].groupby('family'):
   if len(t)<2:continue
   j=t.index;out.append(rms(p[j]-alpha[j]*sign*factor(t.zspec.median())))
  print(sign,np.nanmedian(out))
 if os.path.exists(fil(team,'psi')):
  z,h=fits.getdata(fil(team,'psi'),header=True);sp=np.abs(WCS(h).pixel_scale_matrix[0,0]*3600)
  px,py=WCS(h).all_world2pix(ra,dec,0)
  px,py=np.rint(px).astype(int),np.rint(py).astype(int)
  j=(px>1)&(px<z.shape[1]-2)&(py>1)&(py<z.shape[0]-2)
  xx,yy=px[j],py[j]
  grad=np.c_[(z[yy,xx+1]-z[yy,xx-1]),(z[yy+1,xx]-z[yy-1,xx])]/(2*sp)
  print('scale',sp,'psi',np.percentile(z,[0,50,100]),'gradient/alpha',np.percentile(grad/alpha[j],[10,50,90],axis=0))
if __name__=='__main__':
 for team in sys.argv[1:]:trial(team)
 k=sample('cats','kappa',ra,dec);g=sample('cats','gamma',ra,dec)
 mu_obs=sample('cats','z02-magnif',ra,dec);f=factor(2)
 print('mu',f,np.percentile(abs(abs(1/((1-f*k)**2-(f*g)**2)/mu_obs)-1),[25,50,90]))
