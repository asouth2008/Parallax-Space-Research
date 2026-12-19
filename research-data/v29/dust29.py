"""Matched M31 quadrants in photographic intensity. No magnitude calibration."""
from planes29 import *
from scipy.ndimage import median_filter
def test():
 planes={k:fits.getdata(raw/(k+'.fits')).astype(float) for k in ['red','blue','K']}
 w=WCS(fits.getheader(raw/'red.fits'))
 i,j=np.indices((800,800));z,e,n=project(*w.pixel_to_world_values(j,i)).transpose(2,0,1)
 x,y,r,b=disk(e/z*785,n/z*785)
 rows=[]
 for key,a in planes.items():
  p=median_filter(a,5)
  for sig in [6,12,24]:
   smooth=gaussian_filter(p,sig)
   # sky pedestal cancels from intensity deviations; use troughs vs peaks.
   l=smooth-p
   for lo in [3,6,9,12,15,18]:
    for half in [-1,1]:
     for side in [-1,1]:
      u=(r>=lo)&(r<lo+3)&(x*half>0)&(y*side>0)
      pos,neg=np.percentile(l[u],[90,10])
      rows.append(dict(band=key,scale=sig,lo=lo,half=half,side=side,trough=pos,peak=-neg,level=np.median(p[u])))
 tab('dust29.csv',rows)
 for k in planes:
  for sig in [6,12,24]:
   m=np.array([t['trough'] for t in rows if t['band']==k and t['scale']==sig]).reshape(-1,2);d=m[:,1]/m[:,0]
   print(k,sig,np.median(d),sum(d>1),d.round(1))
 pic([median_filter(planes[k],3)[::-1] for k in ['K','red','blue']],505).save('raw/m31.jpg',quality=92)
if __name__=='__main__':test()
