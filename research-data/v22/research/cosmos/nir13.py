from spiral13 import *
def add():
 p=V/'f335m.fits'
 with fits.open(V/'f770w.fits') as f:w0=WCS(f[1].header);H,W=f[1].shape
 with fits.open(p) as f:
  w=WCS(f[1].header);pix=np.linalg.norm(w.pixel_scale_matrix[0])*3600;assert f[1].header['BUNIT']=='MJy/sr'
  a=f[1].data.astype(np.float32);a[f['WHT'].data<=0]=np.nan
  print(a.shape,pix,w.all_world2pix(ra,de,0),flush=True)
  d=f[1].header.get('DATE-BEG',f[0].header.get('DATE-BEG'))
  x=np.linspace(0,W-1,30);y=np.linspace(0,H-1,40)
  from scipy.interpolate import RectBivariateSpline
  def project(u):return RectBivariateSpline(y,x,u)(np.arange(H),np.arange(W)).astype('f')
  X,Y=map(project,w.all_world2pix(*w0.all_pix2world(*np.meshgrid(x,y),0),0))
  z=cv2.remap(a,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=float('nan'))
  lo,hi=np.nanpercentile(z,[2,99.93]);vis=np.arcsinh(26*np.nan_to_num(np.clip((z-lo)/(hi-lo),0,1)))/np.arcsinh(26)
  im=cv2.resize(np.uint8(vis[::-1]*255),(756,1040),interpolation=cv2.INTER_AREA)
  cv2.imwrite('/tmp/nir13.jpg',im)
  save('spiral_nir',pd.DataFrame([dict(file=p.name,url=files()[p.name],sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),day=d,pixel=pix)]))
  db=json.loads(Path('assets/whorl13').read_text());db['images']=db['images'][:5]+[jpg(im)]
  df=pd.read_csv(R/'spiral_peaks.csv').query('dx==0 and dy==0').copy()
  for fwh in [1.,1.4]:
   # Approximately 0.11 arcsec F335M point response.
   g=lambda v:cv2.GaussianBlur(v.astype('f'),(0,0),np.sqrt(fwh**2-.11**2)/2.35482/.110925854,borderType=cv2.BORDER_CONSTANT)
   wt=g(np.isfinite(z));v=np.where(wt>.995,g(np.nan_to_num(z))/wt,np.nan)
   yy,xx=np.mgrid[-21:22,-21:22];rad=np.hypot(xx,yy)*.110925854
   part=df[df.fwhm==fwh]
   pts=v[part.y.values[:,None,None]+yy,part.x.values[:,None,None]+xx]
   for n,m in [('in',rad<=.65),('out',(rad>=1.4)&(rad<=2.2))]:df.loc[df.fwhm==fwh,n+'f335m']=np.mean(pts[:,m],axis=1)
  print(df[['inf335m','outf335m']].describe())
  save('spiral_compare',df);db['rows']=compact(df,8);pack('whorl13',db)
if __name__=='__main__':add()
