import numpy as np,pandas as pd,cv2 as cv,io
from scipy.spatial import cKDTree
from astropy.wcs import WCS
from pathlib import Path
raw=Path('raw/lensviz').read_text()
def parse(s):
 l=[r for r in s.splitlines() if r and not r.startswith('#')];t=pd.read_csv(io.StringIO('\n'.join([l[0]]+l[3:])),sep='\t',dtype=str);return t.apply(lambda x:x.str.strip())
a=parse(raw.split('#Name: J/MNRAS/473/663/tablea1')[0]);d=parse(raw.split('#Name: J/MNRAS/473/663/tablea1')[1])
w=WCS(naxis=2);w.wcs.crval=[(14/60+18.28/3600)*15,-30-22/60-44.51/3600];w.wcs.crpix=[1,1];w.wcs.cdelt=[1/3600]*2;w.wcs.ctype=['RA---TAN','DEC--TAN']
def uv(t):return np.array(w.all_world2pix(t.RAJ2000.astype(float),t.DEJ2000.astype(float),0)).T
p=uv(a)
im=cv.imread('raw/abell.jpg',cv.IMREAD_REDUCED_COLOR_2)
b=cv.cvtColor(cv.resize(im,None,fx=.5,fy=.5,interpolation=cv.INTER_AREA),cv.COLOR_BGR2GRAY)
b=cv.subtract(b,cv.GaussianBlur(b,(0,0),7));y,x=np.where((b==cv.dilate(b,np.ones((7,7),'uint8')))&(b>24));q=np.c_[x,y];tr=cKDTree(q)
r=np.deg2rad(42.36);B=np.array([[-np.cos(r),-np.sin(r)],[np.sin(r),-np.cos(r)]])/.08
v=p@B+np.array([b.shape[1],b.shape[0]])/2
dist,j=tr.query(v);k=dist<30
ht=np.histogram2d(*(q[j]-v)[k].T,bins=30,range=[[-30,30],[-30,30]])[0];v+=np.array(np.unravel_index(ht.argmax(),ht.shape))*2-29
print('rough',len(a),len(q),k.sum(),ht.max())
for thr in (10,7,4,3,2.5):
 dist,j=tr.query(v);k=dist<thr
 M,mask=cv.estimateAffinePartial2D(p[k],q[j[k]].astype('f'),ransacReprojThreshold=min(thr,2.5));v=p@M[:,:2].T+M[:,2]
 print(k.sum(),mask.sum(),np.median(dist[k]),M)
t=(uv(d)@M[:,:2].T+M[:,2])*2+.5
d['x'],d['y']=t.T;d['family']=d.MUL.str.split('.').str[0]
d.to_csv('lens/images.csv',index=False);print(len(d),d.family.nunique())
np.save('lens/registration.npy',M)
for group,g in d.groupby('family'):
 if len(g)<2:continue
 frames=[]
 for r in g.itertuples():
  x,y=round(r.x),round(r.y);z=im[y-66:y+66,x-66:x+66].copy()
  if z.shape[:2]!=(132,132):continue
  cv.line(z,(65,41),(65,51),(132,243,253),1);cv.line(z,(80,66),(90,66),(132,243,253),1);cv.putText(z,r.MUL,(6,17),0,.45,(241,240,240),1,cv.LINE_AA);frames.append(z)
 if frames:cv.imwrite('lens/arc'+group+'.jpg',np.hstack(frames),[cv.IMWRITE_JPEG_QUALITY,96])
