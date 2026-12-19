from measure15 import *
def extract():
 rows=[];imgs={};frames=[]
 for j,file in enumerate(sorted(V.glob('*s3d.fits'))):
  with fits.open(file) as f:
   h=f[1].header;z=f[1].data;w=WCS(h).celestial;px=np.linalg.norm(w.pixel_scale_matrix[0])*3600
   wave=h['CRVAL3']+h['CDELT3']*(np.arange(len(z))+1-h['CRPIX3'])
   q=f['DQ'].data;z=np.where((q&1)>0,np.nan,z)
   x,y=w.all_world2pix(*world(.16,-.08),0)
   Y,X=np.indices(z.shape[1:]);avg=np.nanmedian(z,axis=0)
   for i in range(4):
    wt=np.where(np.hypot(X-x,Y-y)<.24/px,(avg-np.nanmedian(avg)).clip(0),0);x,y=(wt*X).sum()/wt.sum(),(wt*Y).sum()/wt.sum()
   ra1,de1=w.all_pix2world(x,y,0)
   frames.append(dict(**meta(file),id=j,day=f[0].header['DATE-BEG'],x=x,y=y,pix=px,ra=float(ra1),dec=float(de1)))
   g,l=np.mgrid[-50:51,-50:51]*.03
   imgs[str(j)]=map_coordinates(avg,[y-g/px,x+l/px],order=1,cval=np.nan)
   d=np.hypot(X-x,Y-y)*px
   bg=np.nanmedian(z[:,(d>.42)&(d<.65)],axis=1)
   a=pd.DataFrame(dict(id=j,um=wave))
   for rad in [.16,.22,.30]:
    wt=np.mean([np.hypot(X-x+i,Y-y+k)*px<rad for i in np.arange(-.45,.46,.1) for k in np.arange(-.45,.46,.1)],axis=0)
    sub=z[:,wt>0];ww=wt[wt>0];frac=np.isfinite(sub)@ww/ww.sum()
    a['u'+str(round(rad*100))]=np.where(frac>.90,np.nansum((sub-bg[:,None])*ww,axis=1)*h['PIXAR_SR']*1e12/frac,np.nan)
   rows.append(a)
   print(file.name,x,y,ra1,de1,np.nanmedian(a.u22),flush=True)
 np.savez_compressed(V/'ifu.npz',**imgs);save('ifu_frames',pd.DataFrame(frames));save('ifu_flux',pd.concat(rows).round(8))
def bins():
 a=pd.read_csv(R/'ifu_flux.csv');q=[]
 for i,d in a.groupby('id'):
  for j,v in d.groupby((d.um/.012).astype(int)):
   b=v.dropna()
   if len(b)<4:continue
   q.append([i,b.um.median(),len(b),b.u16.median(),b.u22.median(),b.u30.median(),b.u22.quantile(.16),b.u22.quantile(.84)])
 z=pd.DataFrame(q,columns='id um count u16 u22 u30 low high'.split())
 estimates=[]
 for k in ['F158','F184']:
  t=Table.read(V/(k+'.xml'),format='votable');x=t['Wavelength'].data/1e4;y=t['Transmission'].data
  for i in [0,1]:
   h=z[z.id==i];mask=(x>=h.um.min())&(x<=h.um.max())
   near=cKDTree(h.um.values[:,None]).query(x[:,None])[0];mask&=near<.015
   weight=np.gradient(x)*y/x;frac=weight[mask].sum()/weight.sum()
   if frac<.5:continue
   estimates.append([k,i,frac,*[np.average(np.interp(x[mask],h.um,h[m]),weights=weight[mask]) for m in ['u16','u22','u30']]])
 t=pd.DataFrame(estimates,columns='band id covered u16 u22 u30'.split());print(t.to_string(index=False))
 return dict(ifu_bins=z,ifu_band=t)
if __name__=='__main__':
 extract()
 for k,v in bins().items():save(k,v)
