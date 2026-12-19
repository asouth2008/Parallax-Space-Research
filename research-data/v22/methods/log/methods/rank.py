import cv2 as c
from matchcat import *
import asdf
from scipy.ndimage import gaussian_filter
out=[]
for pr in 'AB':
 pre='' if pr=='A' else pr
 t=read(pre+'f213_cat.parquet')
 rows=[r for r in csv.DictReader(open('log/red-selection.csv')) if r['field']==pr]
 ix=[np.where(t['label']==int(r['label213']))[0][0] for r in rows]
 st=np.zeros((len(ix),5,91,91),'f')
 for k,f in enumerate(sorted(glob.glob(pre+'f*_coadd.asdf'))):
  with asdf.open(f) as af:
   a=af['roman']['data']
   for j,i in enumerate(ix):
    x,y=round(t['x_centroid'][i]),round(t['y_centroid'][i])
    if min(x,y,4999-x,4999-y)>45:st[j,k]=a[y-45:y+46,x-45:x+46]
 Y,X=np.mgrid[-45:46,-45:46];r=np.hypot(Y,X)
 for j,i in enumerate(ix):
  v=st[j]
  if not np.isfinite(v).all() or not v.any():continue
  md=np.median(v[:,(r>=10)&(r<16)],axis=1)
  q=(v[:,r<5]-md[:,None]).sum(1)
  if q[-1]<1.5:continue
  key=(max(0,q[0])+max(0,q[1])+max(0,q[3]))/q[-1]
  out.append([key,pr,int(t['label'][i]),q,v,md])
out.sort(key=lambda z:z[0])
g=[]
for key,pr,l,q,v,md in out[:14]:
 print(pr,l,round(key,2),np.round(q,2))
 h=np.hstack([np.clip(35+52*np.arcsinh((a-m)*40),0,255) for a,m in zip(v,md)]).astype('uint8')[::-1].copy()
 c.putText(h,pr+str(l),(2,14),0,.45,230)
 g.append(h)
c.imwrite('test.jpg',np.vstack([np.hstack(g[i:i+2]) for i in range(0,len(g)-1,2)]))
np.savez_compressed('log/red-checks.npz',images=np.array([z[4] for z in out]),ids=[z[1]+str(z[2]) for z in out],signal=[z[3] for z in out])
