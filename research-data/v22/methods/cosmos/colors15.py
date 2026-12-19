from measure15 import *
def reddest():
 a=pd.read_csv(R/'roman_pairs.csv')
 return a[(abs(a.mag-a.mag[0])<.5)&(a.colorerr<.1)].nlargest(10,'color')
def finer():
 a=reddest();out=[]
 with fits.open(next(V.glob('*f360m*i2d.fits'))) as f:
  w=WCS(f[1].header).celestial;z=f[1].data
  yg,xg=np.mgrid[-50:51,-50:51]*.04
  for r in a.itertuples():
   u,v=w.all_world2pix(r.ra-xg/3600/C,r.dec-yg/3600,0)
   if min(u.min(),v.min())<0 or u.max()>z.shape[1] or v.max()>z.shape[0]:b=np.full(xg.shape,np.nan)
   else:
    x,y=int(u.min()),int(v.min())
    b=map_coordinates(z[y:int(v.max())+2,x:int(u.max())+2],[v-y,u-x],order=1,cval=np.nan)
   out.append(b)
 np.savez_compressed(V/'red.npz',images=np.array(out,dtype='f'))
def follow():
 a=reddest();z=np.load(V/'red.npz')['images'];rows=[];ims=[]
 for b,r in zip(z,a.itertuples()):
  yy,xx=np.mgrid[-50:51,-50:51]*.04;d=np.hypot(xx,yy)
  if not np.isfinite(b[50,50]):rows.append([r.id,False,None,None,None,None]);ims.append(None);continue
  bg=np.nanmedian(b[(d>.45)&(d<.65)]);f=np.nansum(b[d<.22]-bg)*.04**2*1e12/206264.806**2
  y,x=np.unravel_index(np.nanargmax(np.where(d<=.25,b,np.nan)),d.shape)
  rows.append([r.id,True,round(float(d[y,x]),4),float(f),float(b[y,x]),float(bg)])
  l,h=np.nanpercentile(b,[3,99.98]);ims.append(jpg(cv2.applyColorMap(np.uint8(255*np.arcsinh(90*np.nan_to_num((b-l)/(h-l)).clip(0,1))/np.arcsinh(90)),cv2.COLORMAP_INFERNO)))
 t=pd.DataFrame(rows,columns='id covered peak_sep ujy peak_mjysr bg_mjysr'.split())
 print(t.round(3).to_string(index=False));return t,ims
if __name__=='__main__':
 finer();t,ims=follow();save('red_webb',t);pack('reds15',dict(rows=compact(t),images=ims))
