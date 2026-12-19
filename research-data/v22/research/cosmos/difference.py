from pathlib import Path
import numpy as np, pandas as pd,cv2,json,base64
from scipy.ndimage import gaussian_filter
files=sorted(Path('../photometry/cut').glob('L*.npz'))
idx=np.load(files[0])['ids']+1
frames=np.stack([np.load(p)['data'] for p in files])
y,x=np.mgrid[-40:41,-40:41];r=np.hypot(x,y)
def bg(a):return a-np.nanmedian(a[..., (r>=8)&(r<=12)],axis=-1)[...,None,None]
frames=frames.astype("d")
out=[];rows=[];stuff={}
def cent(a,rad=4):
 m=r<=rad;g=np.maximum(a[m],0);return np.array([g@x[m],g@y[m]])/g.sum()
for j,id in enumerate(idx):
 a=frames[:,j]
 if not np.isfinite(a[:,r<=12]).all():continue
 a=bg(a)
 sel=np.argsort(a[:,r<=4].sum(1))
 hi=sel[-2:];lo=sel[:2]
 b=a[hi].mean(0);f=a[lo].mean(0);dif=b-f
 for sig in [0.,.8,1.2]:
  h=gaussian_filter(b,sig);v=gaussian_filter(f,sig);q=h-v
  for rad in [3,4,5]:
   med=cent(q,rad);ref=cent(h,rad);m=r<=rad
   rows.append([id,sig,rad,*(files[k].stem for k in [*hi,*lo]),*med,*ref,np.linalg.norm(med-ref),q[m].sum()/h[m].sum()])
 if id not in (11969,20186):continue
 print(id,lo,hi)
 crop=lambda a:a[23:58,23:58][::-1]
 top=b[r<3].max()
 def stretch(a):return np.uint8(255*np.clip(np.arcsinh(12*np.nan_to_num(crop(a))/top)/np.arcsinh(12),0,1))
 def cell(a):return cv2.resize(a,(217,217),interpolation=cv2.INTER_CUBIC)
 base=lambda v: cv2.applyColorMap(cell(stretch(v)),cv2.COLORMAP_INFERNO)
 q=cell(crop(gaussian_filter(np.nan_to_num(dif),.8)));q=np.clip(q/np.max(abs(q[85:132,85:132])),-1,1)
 pos=np.maximum(q,0)[:,:,None];neg=np.maximum(-q,0)[:,:,None]
 diff=np.uint8([29,15,8]+pos*[171,229,115]+neg*[55,117,243])
 pic=np.hstack([base(b),base(f),diff])
 for k in range(3):
  cx=108+217*k;cy=108
  for s in [1,-1]:
   cv2.line(pic,(cx+30*s,cy),(cx+43*s,cy),(255,245,230),1)
   cv2.line(pic,(cx,cy+30*s),(cx,cy+43*s),(255,245,230),1)
 for i,img in enumerate([b,f,dif]):
  bad=cv2.resize(np.uint8(~np.isfinite(crop(img))),(217,217),interpolation=cv2.INTER_NEAREST)>0
  pic[:,217*i:217*(i+1)][bad]=[63,55,49]
 out.append(pic);cv2.imwrite(f'records/L{id}.png',pic)
 stuff['L'+str(id)]='data:image/png;base64,'+base64.b64encode(cv2.imencode('.png',pic)[1]).decode()
t=pd.DataFrame(rows,columns='target sigma radius bright1 bright2 faint1 faint2 dx dy bx by pixels contrast'.split())
t.to_csv('records/difference.csv',index=False)
print(t[t.target.isin([20186,11969])].groupby('target')[['pixels','contrast']].agg(['min','max','median']))
cv2.imwrite('compare.png',np.vstack(out))
Path('assets/dips').write_text(json.dumps(stuff))
