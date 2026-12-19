from skynodes import *
from detector import D
from scipy.ndimage import gaussian_filter
rows=[];box={};cols=[]
b=pd.read_csv(R/'track_fit.csv')
# SCI pixel intensity and local solid angle. Use the same function for every dither.
Y,X=np.mgrid[-48:49,-48:49]
def phot(v,w,x,y):
 ra,dec=w.all_pix2world([x,x+1,x],[y,y,y+1],0)
 J=np.array([np.diff(ra[:2]).tolist()+[ra[2]-ra[0]],[dec[1]-dec[0],dec[2]-dec[0]]])*3600
 J[0]*=np.cos(np.deg2rad(dec[0]))
 area=abs(np.linalg.det(J))
 def rho(u,t):return np.hypot(J[0,0]*u+J[0,1]*t,J[1,0]*u+J[1,1]*t)
 r=rho(X,Y);bg=np.nanmedian(v[(r>1.06)&(r<1.42)]);v=v-bg
 sy,sx=np.unravel_index(np.argmax(np.where(r<.7,gaussian_filter(np.nan_to_num(v),1),-np.inf)),v.shape)
 xx=sx-48;yy=sy-48
 for _ in range(6):
  d=rho(X-xx,Y-yy);wt=np.exp(-.5*(d/.125)**2)*np.maximum(0,np.nan_to_num(v))
  xx=(wt*X).sum()/wt.sum();yy=(wt*Y).sum()/wt.sum()
 d=rho(X-xx,Y-yy)
 row=dict(peak=np.nanmax(v[d<.15]),dx=xx,dy=yy,sky=bg,area_as2=area,core_bad=int(np.sum(~np.isfinite(v[d<.13]))))
 for k in [16,28,40,60]:
  mask=(d<k*.01).astype(float);u=np.abs(d-k*.01)<.04
  mask[u]=np.mean([rho(X[u]-xx+a,Y[u]-yy+b)<k*.01 for a in np.arange(-.4,.41,.2) for b in np.arange(-.4,.41,.2)],0)
  row['nJy'+str(k)]=np.nansum(v*mask)*area*1e15/206264.806**2
  row['bad'+str(k)]=int(np.sum((mask>.1)&~np.isfinite(v)))
 return row
for p in sorted(D.glob('*.fits.sci')):
 with fits.open(p) as h:
  w=WCS(h[1].header);assert h[1].header['BUNIT']=='MJy/sr' and h[0].header['FILTER']=='F115W'
  data=h[1].data
  for t in b.itertuples():
   a,d=w.all_world2pix([[t.ra,t.dec]],0,quiet=True)[0]
   if not (48<a<1999 and 48<d<1999):continue
   x,y=round(a),round(d)
   v=data[y-48:y+49,x-48:x+49].astype('f')
   name=p.stem;dt=h[0].header['DATE-OBS'];meta=phot(v,w,x,y)
   rows.append(dict(label=t.label,product=name,day=dt,utc=h[0].header['TIME-OBS'],detector=h[0].header['DETECTOR'],cx=x,cy=y,**meta,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/'+name))
   box[name]=v
s=pd.DataFrame(rows)
save('detector_flux',s)
np.savez_compressed(R/'dithers.npz',**box)
print(s[['label','day','product','dx','dy','peak','nJy16','nJy28','nJy40','nJy60','core_bad','bad40']].round(2).to_string(index=False))
print(s[s.core_bad==0].groupby(['label','day']).nJy40.describe())
