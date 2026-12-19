import cv2 as cv, numpy as np, pandas as pd, json
from pathlib import Path
from scipy.spatial import cKDTree
cv.setNumThreads(2);cv.setRNGSeed(771)
def read(y):
 a=cv.imread('motion/'+str(y)+'.jpg',0)
 assert a.shape==(3864,3864)
 return a
def points(a):
 l=cv.GaussianBlur(a,(0,0),1.5);y,x=np.where((l==cv.dilate(l,np.ones((9,9),np.uint8)))&(l>48));out=[]
 for u,v in zip(x,y):
  if min(u,v,3864-u,3864-v)<13:continue
  patch=a[v-11:v+12,u-11:u+12].astype(float)
  top=float(l[v,u]);ring=patch[0::22,:].ravel().tolist()+patch[:,0::22].ravel().tolist()
  if np.percentile(ring,90)>top*.53 or top-np.median(ring)<50:continue
  h=(patch[5:-5,5:-5]-np.median(ring)).clip(min=0)
  s=h.sum();w=np.arange(-6,7)
  out.append([u+h.sum(0)@w/s,v+h.sum(1)@w/s])
 return np.array(out)
a,b=read(1999),read(2024)
p,q=points(a),points(b);dist,ix=cKDTree(q).query(p);u=p[dist<15];v=q[ix[dist<15]]
T,ok=cv.estimateAffine2D(u,v,ransacReprojThreshold=2.6,confidence=.999,refineIters=30)
err=np.linalg.norm(u@T[:,:2].T+T[:,2]-v,axis=1)
print(len(p),len(q),len(u),ok.sum(),T,np.median(err[ok.ravel()==1]),flush=True)
pd.DataFrame(np.c_[u,v,err,ok],columns='x y x2 y2 residual_pix used'.split()).to_csv('records/crab_stars.csv',index=False)
b=cv.warpAffine(b,T,(3864,3864),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP)
def fil(a):
 aa=cv.GaussianBlur(a.astype('float32'),(0,0),2.1)
 return (aa-cv.GaussianBlur(aa,(0,0),11)).clip(-50,50)
A,B=fil(a),fil(b)
def patch(a,x,y,k):return a[y-k:y+k+1,x-k:x+k+1]
def corr(a,b,x,y,h,w):
 s=patch(a,x,y,h);d=patch(b,x,y,h+w);r=cv.matchTemplate(d,s,cv.TM_CCOEFF_NORMED)
 _,peak,_,(i,j)=cv.minMaxLoc(r)
 r[max(0,j-9):j+10,max(0,i-9):i+10]=-10
 return i-w,j-w,peak,peak-r.max()
rows=[]
for h in [52,72]:
 for x in range(235,3650,100):
  for y in range(235,3650,100):
   if (patch(b,x,y,h+65)==0).mean()>.05 or patch(A,x,y,h).std()<5 or np.min(np.hypot(p[:,0]-x,p[:,1]-y))<h*.9:continue
   dx,dy,cc,gap=corr(A,B,x,y,h,80);ex,ey,c2,gap2=corr(B,A,x+dx,y+dy,h,80)
   good=min(cc,c2)>.60 and min(gap,gap2)>.065 and np.hypot(dx+ex,dy+ey)<=3 and max(abs(dx),abs(dy))<80
   rows.append([h,x,y,dx,dy,cc,gap,c2,gap2,np.hypot(dx+ex,dy+ey),int(good)])
r=pd.DataFrame(rows,columns='half x y dx dy correlation gap reverse reverse_gap closure_pix accepted'.split())
def fit(s):
 x=s[['x','y']].values;y=s[['dx','dy']].values;keep=np.ones(len(s),bool)
 for i in range(5):
  j=x[keep];k=y[keep];g=((k-k.mean(0))*(j-j.mean(0))).sum()/((j-j.mean(0))**2).sum()
  center=j.mean(0)-k.mean(0)/g;res=np.linalg.norm(y-(x-center)*g,axis=1);keep=res<max(6,np.median(res)*3)
 return g,center,res,keep
def results(s):
 g,c,res,k=fit(s);w=s.copy()
 w['residual_pix']=res;w['inlier']=k.astype(int)
 w['offset_pix']=np.hypot(w.x-c[0],w.y-c[1]);w['radial_pix']=((w.x-c[0])*w.dx+(w.y-c[1])*w.dy)/w.offset_pix
 w['translated_arcsec']=w.radial_pix*360/3864
 w['sector']=((np.arctan2(w.y-c[1],w.x-c[0])*4/np.pi+8)%8).astype(int)
 spread=[fit(w[w.sector!=i])[0] for i in range(8)]
 print(s.half.iloc[0],len(s),sum(k),g,c,np.median(res),min(spread),max(spread),flush=True)
 return w,dict(fraction=g,center=c.tolist(),n=len(w),used=int(sum(k)),loo=spread,median=float(np.median(res)))
data=[];summary=[]
for h in [52,72]:
 s=r[(r.half==h)&(r.accepted==1)];w,info=results(s);summary.append(info)
 data.append(w)
d=pd.concat(data);r.join(d.drop(columns=r.columns)).to_csv('records/crab_matches.csv',index=False)
m=d[(d.half==52)&(d.inlier==1)]
print(m.groupby('sector').radial_pix.agg(['size','median']))
meta=dict(fits=summary,affine=T.tolist(),stars=int(ok.sum()),referr=float(np.median(err[ok.ravel()==1])),points=m[['x','y','dx','dy','correlation','translated_arcsec']].round(4).values.tolist())
Path('assets/crab').write_text(json.dumps(meta))
