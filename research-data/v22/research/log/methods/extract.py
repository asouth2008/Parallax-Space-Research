import asdf,numpy as np,glob,os,sys
from astropy.table import Table
for prefix in sys.argv[1:]:
 pp='U' if prefix=='C' else prefix
 for r in Table.read(pp+'products.ecsv'):
  if r['file_suffix']!='_coadd':continue
  filt=r['filename'].split('_')[-2]; f=pp+filt+'_coadd.asdf'
  if not os.path.exists(f) or os.stat(f).st_size!=r['size']:continue
  dest='log/'+prefix+'_'+filt+'.npz'
  if os.path.exists(dest) and prefix!='C':continue
  with asdf.open(f,lazy_load=True,memmap=True) as ff:
   a=ff['roman'];w=a['meta']['wcs']
   ra,de=dict(A=(52.347729,-52.6604703),B=(52.18578,-52.67621),C=(50.951462,-37.132086),D=(50.819765,-37.282230))[prefix]
   x,y=w.invert(ra,de); print(prefix,filt,x,y,w(x,y),flush=True)
   x,y=int(round(float(x))),int(round(float(y)))
   d=120 if prefix=="C" else 160
   sl=np.s_[y-d:y+d+1,x-d:x+d+1]
   np.savez_compressed(dest,data=a['data'][sl],err=a['err'][sl],weight=a['weight'][sl],xy=[x,y],sky=w(x,y),unitstep=[w(x+1,y),w(x,y+1)])
