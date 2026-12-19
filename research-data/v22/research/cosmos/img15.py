from measure15 import *
def grid(f):
 h=f[1].header;w=WCS(h).celestial
 # tabulate the tangent mapping at knots to include projection and distortion
 yg,xg=np.mgrid[-400:401:20,-400:401:20]*.05
 x,y=w.all_world2pix(*world(-xg,-yg),0)
 yy,xx=np.mgrid[0:801,0:801]/20
 x,y=[map_coordinates(a,[yy,xx],order=1) for a in [x,y]]
 z=f[1].data
 valid=(x>=0)&(x<z.shape[1]-1)&(y>=0)&(y<z.shape[0]-1)
 if valid.sum()==0:return np.full((801,801),np.nan,'f')
 l=max(int(x.min())-1,0);b=max(int(y.min())-1,0)
 a=z[b:int(y.max())+3,l:int(x.max())+3].astype('f')
 return map_coordinates(a,[y-b,x-l],order=1,cval=np.nan)
def transform():
 out={};obs=[]
 for file in sorted([*V.glob('hst*fits'),*V.glob('jw*i2d.fits')]):
  with fits.open(file) as f:
   z=grid(f);h=f[1].header
   if file.name.startswith('hst'):
    k=('red' if 'f814w' in file.name else 'hst')+file.name.split('_')[2]
    factor=h['PHOTFLAM']*h['PHOTPLAM']**2/2.99792458e18*1e29/(np.linalg.det(WCS(h).celestial.pixel_scale_matrix).__abs__()*3600**2)
   else:
    k=file.name.split('-')[1][:4]+'_'+file.name.split('-')[-1][:5]
    factor=1e12/206264.806**2
   z*=factor
   obs.append(dict(**meta(file),id=k,valid=np.isfinite(z).mean(),factor=factor,day=f[0].header['DATE-OBS']))
   print(k,obs[-1]['valid'],np.isfinite(z[400,400]),np.nanmax(z),flush=True)
   if np.isfinite(z[400,400]):out[k]=z
 np.savez_compressed(V/'planes.npz',**out);save('n300_images',pd.DataFrame(obs))
def peaks(a):
 z=gaussian_filter(np.nan_to_num(a),.8);y,x=np.where((z==maximum_filter(z,5))&(z>np.nanmedian(a)+.5))
 j=np.argsort(z[y,x])[::-1];x=x[j];y=y[j]
 good=(x>=10)&(x<791)&(y>=10)&(y<791);x=x[good][:1750];y=y[good][:1750]
 yy,xx=np.mgrid[-3:4,-3:4]
 for i in range(3):
  v=map_coordinates(z,[y[:,None,None]+yy,x[:,None,None]+xx],order=1)
  w=(v-np.median(v[:,np.hypot(xx,yy)>3],axis=1)[:,None,None]).clip(0)*np.exp(-.5*(xx*xx+yy*yy)/2)
  x=x+(xx*w).sum((1,2))/w.sum((1,2));y=y+(yy*w).sum((1,2))/w.sum((1,2))
 return np.c_[400-x,400-y]*.05
def reg(X,B):
 pts=X[:600];v=cKDTree(B).query_ball_point(pts,.8)
 dif=np.vstack([B[j]-pts[i] for i,j in enumerate(v) if len(j)])
 a=np.arange(-.82,.83,.04);l=np.histogram2d(*dif.T,bins=(a,a))[0];shift=a[np.array(np.unravel_index(l.argmax(),l.shape))]+.02
 for r in [.1,.07,.05]:
  d,j=cKDTree(B).query(pts+shift);good=d<r
  shift=np.median(B[j[good]]-pts[good],axis=0)
 return shift,good.sum(),np.median(d[good])
def register():
 f=pd.read_csv(R/'wfi_catalog.csv');ims=np.load(V/'planes.npz')
 h=peaks(ims['hst38']);ref=f.query('band=="f062"')[['e','n']].to_numpy()
 t,n,r=reg(h,ref);print('base',t,n,r);out={}
 for k,a in ims.items():
  x=peaks(a);v,m,e=reg(x,h+t);out[k]=(v,m,e)
  y=x+v;print(k,v,m,round(e,4),y[np.argsort(np.linalg.norm(y,axis=1))[:3]].round(3))
 return out
if __name__=='__main__':transform();register()
