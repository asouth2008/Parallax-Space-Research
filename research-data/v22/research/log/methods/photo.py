import numpy as np,glob,cv2 as c,csv
from scipy.ndimage import gaussian_filter,map_coordinates
from astropy.coordinates import SkyCoord
with open('log/contrast.csv','w') as ff:
 w=csv.writer(ff);w.writerow(['band','radius_pixels','post_smoothing_sigma_px','background','N_signal','S_signal','N_over_S'])
 for f in sorted(glob.glob('log/A_f*.npz')):
  a=np.load(f)['data'].astype(float)
  Y,X=np.indices(a.shape);X=X-159.823;Y=Y-160.487
  for rad in [3,4,5]:
   for sig in [0,1.5]:
    v=gaussian_filter(a,sig)
    for bg in ['reflected','local']:
     sums=[]
     for x,y in [(15.62,26.6),(-2.17,-30.66)]:
      r=np.hypot(X-x,Y-y)
      if bg=='local':b=np.median(v[(r>7)&(r<11)])
      else:b=map_coordinates(v,[160.487-Y,159.823-X],order=1)
      sums.append((v-b)[r<=rad].sum())
     w.writerow([f[6:10],rad,sig,bg,*sums,sums[0]/sums[1]])
     if rad==4 and sig==0:print(f,bg,np.round(sums,3),round(sums[0]/sums[1],3))
