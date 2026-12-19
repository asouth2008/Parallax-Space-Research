from skynodes import *
from phangs13 import V,files
from scipy.ndimage import gaussian_filter,maximum_filter
bands=['f770w','f1000w','f1130w','f2100w']
fwh=[.301,.356,.390,.685]
ra,de,mpc=24.173958,15.783667,9.84
def run():
 imgs=[];rec=[]
 for k in bands:
  p=V/(k+'.fits')
  with fits.open(p) as f:
   w=WCS(f[1].header)
   if len(imgs)==0:
    w0=w;pix=np.linalg.norm(w.pixel_scale_matrix[0])*3600;x0,y0=w.all_world2pix(ra,de,0)
   dx0,dy0=np.array(w.all_world2pix(ra,de,0))-[x0,y0];assert np.allclose(w.pixel_scale_matrix,w0.pixel_scale_matrix,atol=1e-12)
   assert f[1].header['BUNIT']=='MJy/sr'
   a=f[1].data.astype(np.float32);a[f['WHT'].data<=0]=np.nan
   a=cv2.warpAffine(a,np.float32([[1,0,-dx0],[0,1,-dy0]]),(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR,borderValue=float("nan"));imgs.append(a)
   rec.append(dict(band=k,dx0=dx0,dy0=dy0,product=files()[p.name].split('/')[-1],url=files()[p.name],sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),day=f[1].header.get('DATE-BEG',f[0].header.get('DATE-BEG')),pixel=pix))
   print(k,a.shape,np.nanpercentile(a,[25,50,90,99,99.99]),flush=True)
 save('spiral_frames',pd.DataFrame(rec))
 def blur(F):
  buf=[]
  for a,r in zip(imgs,fwh):
   sig=np.sqrt(F**2-r**2)/2.35482/pix
   g=lambda z:cv2.GaussianBlur(z.astype('f'),(0,0),sig,borderType=cv2.BORDER_CONSTANT)
   b=g(np.isfinite(a));buf.append(np.where(b>.995,g(np.nan_to_num(a))/b,np.nan))
  return np.stack(buf)
 b=blur(1.0);z=b[1];good=np.isfinite(b).all(0)
 sel=(z==maximum_filter(np.nan_to_num(z),size=25))&(z>np.nanpercentile(z,95))&(cv2.erode(good.astype('uint8'),np.ones((55,55),np.uint8))>0)
 y,x=np.where(sel);ids=np.argsort(-z[y,x]);xy=[]
 for i in ids:
  if all((x[i]-u)**2+(y[i]-v)**2>=(5/pix)**2 for u,v in xy):xy.append((x[i],y[i]))
 x,y=np.array(xy).T;print('peaks',len(x),flush=True)
 p=pd.DataFrame(dict(peak=np.arange(len(x))+1,x=x,y=y));p['ra'],p['dec']=w0.all_pix2world(x,y,0)
 p['projected_pc']=np.hypot(x-x0,y-y0)*pix*mpc*1e6/206264.806
 Y,X=np.mgrid[-22:23,-22:23];rr=np.hypot(X,Y)*pix
 out=[]
 for f in [1.,1.4]:
  if f!=1:b=blur(f)
  for dx,dy in [(0,0),(-45,0),(45,0),(0,-45),(0,45)]:
   t=p.copy();t['fwhm']=f;t['dx']=dx;t['dy']=dy
   u=np.clip(x[:,None,None]+X+dx,0,z.shape[1]-1);v=np.clip(y[:,None,None]+Y+dy,0,z.shape[0]-1)
   for n,m in [('in',rr<=.65),('out',(rr>=1.4)&(rr<=2.2))]:
    for k,wave in enumerate(bands):t[n+wave]=np.mean(b[k,v[:,m],u[:,m]],axis=1)
    t[n+'R']=(t[n+'f770w']+t[n+'f1130w'])/t[n+'f2100w']
   t['fold']=t.inR/t.outR
   t['valid']=(t[['inf770w','inf1130w','inf2100w','outf770w','outf1130w','outf2100w']]>.3).all(axis=1)
   out.append(t)
   if dx==dy==0:
    cuts=b[:,v,u].transpose(1,0,2,3)
    np.save(V/('profiles'+str(int(f*10))+'.npy'),cuts)
 t=pd.concat(out,ignore_index=True)
 print(t[t.valid].groupby(['fwhm','dx','dy']).fold.agg(['count','median']))
 for f in [1,1.4]:
  d=t.query('dx==0 and dy==0 and valid and fwhm==@f')
  print('central',f,len(d),sum(d.fold<1),d.fold.median(),d.inR.median(),d.outR.median(),d.iloc[0].to_dict())
 save('spiral_peaks',t)
 # Scaled, north-up copies for inspection. Never measured from the JPEGs.
 def show(a):
  low,high=np.nanpercentile(a,[1,99.95]);z=np.arcsinh(30*np.clip(np.nan_to_num((a-low)/(high-low)),0,1))/np.arcsinh(30)
  return cv2.resize(np.uint8(z[::-1]*255),(756,1040),interpolation=cv2.INTER_AREA)
 layers=[show(a) for a in imgs]
 color=np.stack([layers[0],layers[2],layers[3]],axis=2)
 color[:,:,1]=(color[:,:,1]*.87).astype('u1')
 cv2.imwrite('/tmp/m7413.jpg',color)
 pack('whorl13',dict(pix=pix,x0=float(x0),y0=float(y0),images=[jpg(a) for a in [color,*layers]],rows=compact(t.query('dx==0 and dy==0'),7),width=z.shape[1],height=z.shape[0]))
if __name__=='__main__':run()
