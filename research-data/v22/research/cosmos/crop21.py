from skynodes import *
from scipy.ndimage import maximum_filter
import io
D=Path('vault21')
def header(k):
 p=D/(k+'_0_115200.bin')
 with fits.open(io.BytesIO(p.read_bytes())) as h:return WCS(h[1].header).celestial,h[1].fileinfo()['datLoc'],h[1].header['NAXIS1']
def offsets():
 q=[]
 for r in pd.read_csv(D/'receipts.csv').itertuples():
  if '212' not in r.layer:continue
  z=np.load(D/(r.layer+'.npy'))
  w,_,_=header(r.product);M=w.pixel_scale_matrix*3600
  y,x=np.where(maximum_filter(z,5)==z)
  def centroid(x,y):
   v=z[y-2:y+3,x-2:x+3];b=(v-np.median(v)).clip(0);return np.array([x,y])+(np.mgrid[-2:3,-2:3][::-1]*b).sum(axis=(1,2))/b.sum()
  c=centroid(round(x[z[y,x].argmax()]),round(y[z[y,x].argmax()]))
  for a,b in zip(x,y):
   if min(a,b,len(z)-1-a,len(z)-1-b)<2 or z[b,a]<.18*z.max() or np.hypot(a-c[0],b-c[1])<.2/r.step:continue
   e,n=M@(centroid(a,b)-c);q.append([r.layer,e,n,np.hypot(e,n),z[b,a]/z.max()])
 t=pd.DataFrame(q,columns='layer east north distance peak_ratio'.split());print(t);t.to_csv(D/'companions.csv',index=False)
def cut():
 t=pd.read_csv(R/'brick_stars.csv');q=t[t.id.isin([65,22,24])];meta=pd.read_csv(R/'brick_frames.csv',dtype={'band':str});out={};rows=[]
 for r in meta.itertuples():
  if r.key.startswith('brick'):continue
  k=r.key;w,off,W=header(k);z=np.frombuffer((D/(k+'_'+str(int(r.start))+'_'+str(int(r.length))+'.bin')).read_bytes(),'>f4').reshape(-1,W);lo=(r.start-off)/(4*W)
  M=cv2.invertAffineTransform(np.array([[r.xx,r.xy,r.tx],[r.yx,r.yy,r.ty]]))
  for s in q.itertuples():
   u,v=(M@[s.x,s.y,1]-120)*.088;x,y=w.all_world2pix(266.535-u/3600/np.cos(np.radians(-28.705)),-28.705-v/3600,0)
   N=32;yy,xx=np.mgrid[-N:N+1,-N:N+1]*.021;dx,dy=np.einsum('ij,jkl->ikl',np.linalg.inv(w.pixel_scale_matrix)*1/3600,np.array([-xx,-yy]))
   o=map_coordinates(z,[y-lo+dy,x+dx],order=1,cval=np.nan);out[str(s.id)+'_'+r.band]=o
   p=(o==maximum_filter(o,5))&(np.hypot(xx,yy)<.48)
   peaks=sorted([(o[i,j],xx[i,j],yy[i,j]) for i,j in np.argwhere(p)],reverse=True)
   for j,(h,a,b) in enumerate(peaks[:4]):rows.append([s.id,r.band,j+1,h,-a,-b])
 np.savez_compressed(D/'detail.npz',**out)
 t=pd.DataFrame(rows,columns='id band rank brightness east north'.split());t.to_csv(D/'peaks.csv',index=False)
 from brick21 import stretch
 cv2.imwrite('/tmp/fine21.jpg',np.vstack([np.hstack([cv2.resize(stretch(out[str(i)+'_'+k]),(141,141)) for k in ['182','212','405','410','466']]) for i in [65,22,24]]))
if __name__=='__main__': offsets();cut()
