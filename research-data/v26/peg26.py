"""Pegasus W matched-area CMD and independent Hubble peaks. Pass previous evidence25."""
from get26 import *
from astropy.table import Table
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates,gaussian_filter
from PIL import Image
import sys,warnings
warnings.filterwarnings('ignore')
ra,dec=358.3124279166667,22.10241111111111
c=np.cos(np.deg2rad(dec))
out=Path('out');pics=out/'figures';pics.mkdir(parents=True,exist_ok=True)
old=json.load(open(sys.argv[1]))['peg']['pairs']
models=[];tabs=[];centers=[];mags=[];images={};masks={};depth=[];pos=[];views={}
def mad(a):return 1.4826*np.nanmedian(abs(a-np.nanmedian(a)))
def save(k,a):
 Image.fromarray(np.uint8(255*np.clip(np.nan_to_num(a),0,1))).resize((624,624),Image.Resampling.LANCZOS).save(pics/(k+'.jpg'),quality=86,optimize=True)
def match(u,v,t):
 d,i=cKDTree(v).query(u)
 return d,i,(d<t)&(np.isfinite(d))&(cKDTree(u).query(v)[1][i]==np.arange(len(u)))
for p in sorted(Path('raw').glob('jw07119*ecsv')):
 t=Table.read(p);tabs.append(t);sky=t['sky_centroid']
 centers.append(np.column_stack([(sky.ra.deg-ra)*c*3600,(sky.dec.deg-dec)*3600]))
 mags.append(np.array(t['aper_total_abmag']))
 r=json.load(open('raw/'+p.name.split('-')[-1][:5]+'.json'))
 models.append(dict(**{k:r[k] for k in ['program','start','end','filter','pipeline','context']},id=p.name,created=str(t.meta['date']),unit='AB',url=base+p.name,sha256=digest(p),bytes=p.stat().st_size))
uy,ux=(np.indices((1201,1201))-600)*.10
rad=np.hypot(ux,uy);rng=np.random.default_rng(2612)
random=rng.uniform(-60,60,(35000,2));keep=np.hypot(*random.T)<60
for u in centers:keep&=cKDTree(u).query(random)[0]>.45
random=random[keep]
def plane(k,psf):
 r=json.load(open('raw/'+k+'.json'));r['filter']='F277W' if k=='old277' else r['filter']
 h=fits.open('raw/'+k+('.hdr' if r['program']==7119 else '.head'))
 hdr=h[1].header;w=WCS(hdr);step=w.proj_plane_pixel_scales()[0].value*3600
 def pix(x,y):
  a,b=w.world_to_pixel_values(ra+x/3600/c,dec+y/3600)
  return a,b-r['y0']
 a=np.memmap('raw/'+k+'.dat',mode='r',dtype='>f4',shape=(r['y1']-r['y0'],h[1].shape[1]))
 cx,cy=pix(0,0);hsize=int(np.ceil(90/step))
 l=max(0,int(cx)-hsize);b=max(0,int(cy)-hsize)
 a=np.array(a[b:int(cy)+hsize,l:int(cx)+hsize],dtype='f4')
 hst=r['program']==16916
 if hst:
  a[a==0]=np.nan
  fac=hdr['PHOTFLAM']*hdr['PHOTPLAM']**2/2.99792458e18*1e32
 else:fac=hdr['PIXAR_SR']*1e15
 models.append(r)
 x,y=pix(-ux,-uy);x-=l;y-=b
 sigma=np.sqrt(.15**2-psf**2)/2.355/step
 mask=gaussian_filter(np.isfinite(a).astype('f4'),sigma)
 clean=gaussian_filter(np.nan_to_num(a),sigma)
 t=map_coordinates(clean,[y,x],order=1,cval=np.nan)
 good=map_coordinates(mask,[y,x],order=1,cval=0)>.98
 t[~good]=np.nan;masks[k]=good
 sky=np.nanmedian(t);noise=mad(t)
 images[k]=np.clip(.035+.174*np.arcsinh((t-sky)/(2.2*noise)),0,1)
 # Fixed-position aperture scatter. No aperture correction or completeness claim.
 X,Y=pix(*random.T);X=np.rint(X-l).astype(int);Y=np.rint(Y-b).astype(int)
 j=int(.36/step)+1
 ok=(X>j)&(Y>j)&(X<a.shape[1]-j)&(Y<a.shape[0]-j)
 dy,dx=np.mgrid[-j:j+1,-j:j+1];rr=np.hypot(dx,dy)*step
 def region(m):return a[Y[ok,None]+dy[m],X[ok,None]+dx[m]]
 core=region(rr<=.12);ann=region((rr>.22)&(rr<=.34))
 f=(core.sum(axis=1)-np.median(ann,axis=1)*core.shape[1])*fac
 blank=np.full(len(random),np.nan);blank[ok]=f
 views[k]=blank
 # Peak registration and shifted counterparts using the independent F090W list.
 bright=(~np.array(tabs[0]['is_extended']))&(mags[0]<24.8)&(np.hypot(*centers[0].T)<55)
 for shift in [0,-2,2]:
  test=centers[0][bright]+[shift,0];a0,b0=pix(*test.T);a0-=l;b0-=b
  offsets=[]
  for xx,yy in zip(a0,b0):
   j=int(np.ceil(.22/step));ix,iy=int(round(xx)),int(round(yy))
   if min(ix,iy)<=j or ix+j>=a.shape[1] or iy+j>=a.shape[0]:continue
   cut=clean[iy-j:iy+j+1,ix-j:ix+j+1]
   if mask[iy,ix]<.98:continue
   py,px=np.unravel_index(np.argmax(cut),cut.shape)
   offsets.append([(ix+px-j-xx)*step,(iy+py-j-yy)*step,cut[py,px]])
  u,v,z=np.array(offsets).T
  hit=(np.hypot(u,v)<.12)&(z>sky+5*noise)
  pos.append(dict(k=k,shift=shift,n=len(z),hit=int(hit.sum()),med=np.median(np.hypot(u[hit],v[hit])) if hit.any() else None,dx=np.median(u[hit]) if hit.any() else None,dy=np.median(v[hit]) if hit.any() else None))
 print(k,'coverage',[np.mean(good[m]) for m in [rad<30,(rad>=30)&(rad<60)]],pos[-3:],flush=True)
for k,s in [('f090w',.034),('f150w',.052),('f277w',.095),('f606w',.09),('f814w',.10),('old277',.095)]:plane(k,s)
for key,a,b in [('hst','f606w','f814w'),('short','f090w','f150w'),('newL','f277w','f277w'),('oldL','old277','old277')]:
 u,v=images[a],images[b];save(key,np.stack([v,.45*v+.55*u,u],axis=-1))
common=masks['f090w']&masks['f150w']
def coverage(xy):
 u,v=np.rint(600-xy.T/.10).astype(int)
 return common[np.clip(v,0,1200),np.clip(u,0,1200)]&(np.hypot(*xy.T)<60)
r=np.linalg.norm(random,axis=1);good=coverage(random)
for k,y in views.items():
 for lo,hi in [(0,30),(30,60)]:
  f=y[good&(r>=lo)&(r<hi)&np.isfinite(y)]
  depth.append(dict(k=k,lo=lo,n=len(f),mad=mad(f),ab5=31.4-2.5*np.log10(5*mad(f)),positive=np.mean(f>np.median(f)+5*mad(f))))
inside=int((common&(rad<30)).sum());outside=int((common&(rad>=30)&(rad<60)).sum())
alpha=inside/outside
U,V,W=centers;A,B,C=mags
rows=[];pairs=[]
def add(tag,cut,r,ratio):
 n=int((cut&(r<30)).sum());m=int((cut&(r>=30)&(r<60)).sum())
 rows.append(dict(tag=tag,inner=n,outer=m,alpha=ratio,excess=n-m*ratio,sigma=np.sqrt(n+m*ratio**2)))
r=np.hypot(*U.T)
for lim in [.05,.09,.15]:
 d,i,hit=match(U,V,lim)
 use=hit&np.isfinite(A+B[i])&coverage(U)
 compact=use&~np.array(tabs[0]['is_extended'])
 add('all'+str(lim),use,r,alpha);add('compact'+str(lim),compact,r,alpha)
 if lim==.09:
  add('both',compact&~np.array(tabs[1]['is_extended'][i]),r,alpha)
  add('bright',compact&(A<24.5),r,alpha)
  add('faint',compact&(A>=24.5),r,alpha)
  for j in np.where(use)[0]:
   pairs.append(dict(a=int(tabs[0]['label'][j]),b=int(tabs[1]['label'][i[j]]),x=U[j,0],y=U[j,1],m=A[j],n=B[i[j]],d=d[j],compact=bool(compact[j]),r=r[j]))
  print('median',np.median(d[use]),'max',A[use].max())
for shift in [-2,2]:
 d,i,hit=match(U+[shift,0],V,.09)
 add('shift'+str(shift),hit&np.isfinite(A+B[i])&coverage(U),r,alpha)
oldpos=np.array([[v['x'],v['y']] for v in old]);R=np.linalg.norm(oldpos,axis=1)
cut=np.array([not v['extended'] for v in old])
add('v25',cut,R,1/3);add('v25bright',cut&np.array([v['m115']<23.5 for v in old]),R,1/3)
cross=[]
for shift in [0,-2,2]:
 d,i,hit=match(oldpos+[shift,0],W,.12)
 ok=cut&coverage(oldpos)&np.isfinite(C[i])&hit
 diff=(C[i]-np.array([v['m277'] for v in old]))[ok]
 cross.append(dict(shift=shift,available=int((cut&coverage(oldpos)).sum()),n=int(ok.sum()),median=float(np.median(diff)) if len(diff) else None,mad=mad(diff) if len(diff) else None,sep=np.median(d[ok]) if ok.any() else None))
print(rows,cross,depth[:4])
data=dict(ra=ra,dec=dec,products=models,depth=depth,rows=rows,cross=cross,pairs=pairs,reg=pos,inside=inside*.01,outside=outside*.01)
(out/'peg.json').write_text(json.dumps(data,default=float,allow_nan=False))
