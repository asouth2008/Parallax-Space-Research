import numpy as np,cv2 as c
from astropy.wcs import WCS
w=WCS(naxis=2);w.wcs.crpix=[1500.5,1500.5];w.wcs.crval=[50.6738,-37.2082];w.wcs.cdelt=[-1/3600,1/3600];w.wcs.ctype=['RA---TAN','DEC--TAN']
M,T=np.load('lfx.npy')
def sky(x,y):
 p=M*((x+1j*y-11.13-11.13j)/23.259)+T
 return w.all_pix2world(p.real,2999-p.imag,0)
