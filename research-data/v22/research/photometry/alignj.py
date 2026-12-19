import numpy as np,cv2 as c,pyarrow.parquet as pq,glob,csv
from scipy.spatial import cKDTree
from astropy.wcs import WCS
w=WCS(naxis=2);w.wcs.crval=[159.212625,-58.62001667];w.wcs.crpix=[1,1];w.wcs.cdelt=[1/3600]*2;w.wcs.ctype=['RA---TAN','DEC--TAN']
def project(x,y):
 a,b=w.all_world2pix(x,y,0)
 return np.c_[a,b]
tab=[]
for f in glob.glob('data/r01059*f213*parquet'):
 t=pq.read_table(f);k=(t['psf_flags'].to_numpy()==0)&(t['psf_flux'].to_numpy()>20000)
 tab.append(project(t['ra'].to_numpy()[k],t['dec'].to_numpy()[k]))
a=np.vstack(tab)
img=c.imread('jw.jpg',c.IMREAD_REDUCED_COLOR_2)
g=c.cvtColor(img,c.COLOR_BGR2GRAY)
s=c.subtract(g,c.GaussianBlur(g,(0,0),6))
y,x=np.where((s==c.dilate(s,np.ones((9,9),'uint8')))&(s>48))
q=np.c_[x,y]
tr=cKDTree(q);r=np.deg2rad(103)
b=np.array([[-np.cos(r),-np.sin(r)],[np.sin(r),-np.cos(r)]])/.06
v=a@b+np.array([3644,2110])
d,j=tr.query(v)
print(len(a),len(x),np.percentile(d,[10,25,50]),flush=True)
shift=(q[j]-v)[d<30];hh,xx,yy=np.histogram2d(*shift.T,range=[[-30,30],[-30,30]],bins=30)
v+=np.array(np.unravel_index(hh.argmax(),hh.shape))*2-29
for thr in (10,7,4,2,1.6):
 d,j=tr.query(v)
 k=d<thr;M,inl=c.estimateAffinePartial2D(a[k],q[j[k]].astype('f'),ransacReprojThreshold=min(thr,3))
 v=a@M[:,:2].T+M[:,2];print(M,inl.sum(),k.sum(),np.median(d[k]))
np.save('regj',M)
rows=list(csv.DictReader(open('jets.csv')))
grid=[]
for row in rows:
 if not row['tile']:continue
 p=project(float(row['ra_deg']),float(row['dec_deg']))@M[:,:2].T+M[:,2];x,y=np.rint(p[0]).astype(int)
 if min(x,y,img.shape[1]-x,img.shape[0]-y)<100:continue
 h=img[y-100:y+100,x-100:x+100].copy()
 c.putText(h,row['MHO'],(5,20),0,.6,(230,255,255),1)
 grid.append(h)
while len(grid)%5:grid.append(np.zeros_like(h))
c.imwrite('jgrid.jpg',np.vstack([np.hstack(grid[i:i+5]) for i in range(0,len(grid),5)]))
