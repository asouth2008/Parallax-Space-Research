"""Empirical check on relative astrometry, not a PSF or distortion solution."""
import numpy as np,json
from scipy.ndimage import gaussian_filter,maximum_filter
from scipy.spatial import cKDTree
def smooth(z,sigma):
 w=gaussian_filter(np.isfinite(z).astype(float),sigma)
 return np.where(w>.65,gaussian_filter(np.nan_to_num(z),sigma)/w,np.nan)

grid=json.load(open('out/grid.json'));results=[]
def peaks(k):
 z=np.load('grids/'+k+'.npz')['z'];s=grid[k]['step']
 r=np.indices(z.shape)-(len(z)-1)/2
 a=smooth(z,.15/s)-smooth(z,.65/s)
 valid=np.isfinite(a)&(np.hypot(*r)*s>12)
 h=np.nan_to_num(a,nan=-1e9)
 y,x=np.where(valid&(maximum_filter(h,11)==h)&(h>np.nanpercentile(h[valid],99.3)))
 return np.c_[x,y]*s
for field,base in [('Bridge','F158'),('Core','F158'),('Pair','F158'),('Spiral','F1280W')]:
 U=peaks(field+base)
 for k in grid:
  if k.startswith(field) and k!=field+base:
   V=peaks(k)
   def mutual(u):
    d,j=cKDTree(V).query(u)
    ok=(d<.45)&(cKDTree(u).query(V)[1][j]==np.arange(len(d)))
    return d[ok],V[j[ok]]-u[ok]
   d,v=mutual(U)
   results.append(dict(id=k,reference=field+base,N=len(d),median=np.median(d),p90=np.percentile(d,90),dxEast=-np.median(v[:,0]),dyNorth=-np.median(v[:,1]),shift3=len(mutual(U+[3,0])[0])))
print([(i['id'],i['N'],round(i['median'],3),i['shift3']) for i in results])
json.dump(results,open('out/registration.json','w'),indent=1,default=float,allow_nan=False)
