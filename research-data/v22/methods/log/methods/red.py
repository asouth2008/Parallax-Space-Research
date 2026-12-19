from matchcat import *
from scipy.spatial import cKDTree
import numpy as np
with open('log/red-selection.csv','w') as f:
 w=csv.writer(f);w.writerow(['field','label213','ra','dec','mag213','err213','nearest_f062_arcsec','nearest_f106_arcsec','nearest_f146_arcsec','nearest_f158_arcsec','nearest_other_f213_arcsec'])
 for pre in ['','B']:
  t=read(pre+'f213_cat.parquet')
  def xy(a):return np.c_[a['ra']*.606,a['dec']]*3600
  a=xy(t)
  ds=[]
  for b in ['062','106','146','158']:
   r=read(pre+'f'+b+'_cat.parquet');ds.append(cKDTree(xy(r)).query(a)[0])
  m=t['kron_abmag'];dm=t['kron_abmag_err']
  near=cKDTree(a).query(a,k=2)[0][:,1]
  good=(m<23)&(dm<.1)&(dm>0)&(t['warning_flags']==0)&(t['image_flags']==0)
  red=good&(np.min(ds,axis=0)>.3)
  print(pre,len(m),good.sum(),red.sum())
  for i in np.where(red)[0]:
   row=[pre or 'A',t['label'][i],t['ra'][i],t['dec'][i],m[i],dm[i],*[d[i] for d in ds],near[i]];w.writerow(row)
   if i in np.where(red)[0][:6] or t['label'][i]==409:print(row[1],row[4],np.round(row[6:],2))
