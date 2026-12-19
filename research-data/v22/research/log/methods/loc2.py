import numpy as np,cv2 as c
from astropy.wcs import WCS
w=WCS(naxis=2);w.wcs.crpix=[1500.5,1500.5];w.wcs.crval=[52.5,-52.596];w.wcs.cdelt=[-1/3600,1/3600];w.wcs.ctype=['RA---TAN','DEC--TAN']
M,T=np.load('lab.npy')
def sky(x,y):
 p=M*((x+1j*y-12-12j)/25)+T
 return w.all_pix2world(p.real,2999-p.imag,0)
for x,y in [(11170,11203),(19238,5206),(20573,2197)]:print(sky(x,y))
