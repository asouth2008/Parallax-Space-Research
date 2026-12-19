from stars import *
from astropy.table import Table
import os,asdf,cv2 as c
ff=sorted([z['filename'] for z in Table.read('Kproducts.ecsv') if z['file_suffix']=='_coadd'])
for j in (0,6,8,15,22,28):
 f='data/'+ff[j]
 dest='cut/L%02d.npz'%j
 if os.path.exists(dest) or not os.path.exists(f):continue
 with asdf.open(f) as af:
  a=af['roman']
  samp=list(dict.fromkeys(leads+list(ii[best[:65]])))
  out={}
  for k in ['data','err','weight']:
   b=np.asarray(a[k])
   out[k]=np.array([b[y-40:y+41,x-40:x+41] if min(x,y,4999-x,4999-y)>40 else np.full((81,81),np.nan,'f') for x,y in np.rint(np.c_[v['x_centroid'][samp,0],v['y_centroid'][samp,0]]).astype(int)])
  np.savez_compressed(dest,**out,ids=samp)
ims=np.stack([np.load(f)['data'][:6,10:71,10:71] for f in sorted(glob.glob('cut/L*.npz'))])
rows=[]
for i in range(6):
 a=ims[:,i,::-1];u=np.nanmedian(a);s=np.nanpercentile(a[:,27:34,27:34],98)
 out=np.clip((a-u)/(s-u)*210+25,0,255).astype('uint8')
 rows.append(np.hstack(out))
c.imwrite('Lstars.png',c.resize(np.vstack(rows),None,fx=2,fy=2,interpolation=c.INTER_CUBIC))
