from long import *
from astropy.table import Table
import asdf,os
os.makedirs('cut',exist_ok=True)
p=Table.read('Gproducts.ecsv')
sizes={r['filename']:r['size'] for r in p}
sel=np.unique([11089,9260,3570,10047,3522,3,131,8157,*ids[:20],*ii[best[:25]]])
pos=np.round(np.array([ts[5][k][sel] for k in ['x_centroid','y_centroid']]).T).astype(int)
for j,f in enumerate(files):
 f=f.replace('cat.parquet','coadd.asdf')
 dest=f'cut/g{j:02}.npz'
 if os.path.isfile(dest) or not os.path.isfile(f) or os.stat(f).st_size!=sizes[f[5:]]:continue
 with asdf.open(f) as af:
  a=af['roman']
  def getim(k):
   arr=np.asarray(a[k]);return np.array([arr[y-47:y+48,x-47:x+48] if min(x,y,4999-x,4999-y)>48 else np.full((95,95),np.nan,dtype='f') for x,y in pos])
  np.savez_compressed(dest,ids=sel,data=getim('data'),err=getim('err'),weight=getim('weight'),pos=pos)
  print(j,flush=True)
