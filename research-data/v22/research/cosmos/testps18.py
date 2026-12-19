from psv18 import *
from scipy.ndimage import gaussian_filter
def maps(n,i,width=3.5):
 p=pd.read_csv('records/planets.csv').query(f'hostname=="Kepler-{n}"').iloc[0]
 with fits.open(V/f'ps{n}{i}.fits') as h:
  v=h[0];w=WCS(v.header).celestial
  x,y=w.all_world2pix(p.ra,p.dec,0);z=v.data.astype(float)
  Y,X=np.indices(z.shape);d=np.hypot(X-x,Y-y)
  for _ in range(5):
   b=np.nanmedian(z[d>9]);wt=(z-b).clip(0)*np.exp(-.5*((X-x)**2+(Y-y)**2)/width**2)
   x=np.nansum(wt*X)/np.nansum(wt);y=np.nansum(wt*Y)/np.nansum(wt)
  s,e=np.mgrid[-80:81,-80:81]*.10
  offsets=np.linalg.inv(w.pixel_scale_matrix)@np.stack([-e.ravel(),-s.ravel()])/3600
  a=map_coordinates(z-b,[y+offsets[1],x+offsets[0]],order=1).reshape(s.shape)
  return a,v.header['MJD-OBS']
def measure(a,x,y,size=.55):
 s,e=np.mgrid[-80:81,-80:81]*.1;d=np.hypot(e+x,s+y);sel=d<=size
 return np.mean(a[sel])-np.mean(a[(d>size+.15)&(d<size+.55)])
def test(n,i):
 a,t=maps(n,i);r=a-a[::-1,::-1]
 x,y=(.86,2.55) if n==66 else (-3.214,-1.515)
 v=measure(r,x,y);angles=np.arange(36)*np.pi/18
 u=[measure(r,x*np.cos(k)-y*np.sin(k),x*np.sin(k)+y*np.cos(k)) for k in angles]
 print(n,i,round(t),np.round([v,max(u),v/np.median(np.abs(u)),np.argmax(u)*10],2),flush=True)
 return cv2.resize(np.uint8(255*np.nan_to_num((r/(4*abs(max(u)))+.5).clip(0,1))),(185,185))
if __name__=='__main__':
 for n in [66,67]:cv2.imwrite('/tmp/testps'+str(n)+'.png',np.hstack([test(n,i) for i in 'grizy']))
