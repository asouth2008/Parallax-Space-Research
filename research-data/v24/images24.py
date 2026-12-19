"""Photometry, finite-resolution controls and figures. Grid step in arcsec."""
import numpy as np, json,os,glob,csv
from scipy.ndimage import gaussian_filter
from scipy.stats import spearmanr
from PIL import Image
from astropy.time import Time
from astropy.coordinates import SkyCoord
os.makedirs('out/figures',exist_ok=True)
meta=json.load(open('out/grid.json'));result={}
def smooth(z,sigma):
 w=gaussian_filter(np.isfinite(z).astype(float),sigma)
 return np.where(w>.65,gaussian_filter(np.nan_to_num(z),sigma)/w,np.nan)
def stretch(z,perc=99.93):
 lo,hi=np.nanpercentile(z,[4,perc])
 return np.clip(np.arcsinh(np.nan_to_num(z-lo)/(hi-lo)*25)/np.arcsinh(25),0,1)
def img(key,v,size=520):
 Image.fromarray((v*255).astype('uint8')).resize((size,size),Image.Resampling.LANCZOS).save('out/figures/'+key+'.jpg',quality=86,optimize=True)
def profile(z,m):
 return [float(np.nanmedian(z[m])),float(np.isfinite(z[m]).mean())]
def calc(field,bands):
 keys=[field+b for b in bands];a=meta[keys[0]];s=a['step'];n=a['grid'];ra,dec=a['center']
 y,x=(np.indices((n,n))-(n-1)/2)*(-s);r=np.hypot(x,y)
 z=[np.load('grids/'+k+'.npz')['z'] for k in keys]
 u=[stretch(smooth(v,(.10 if field in ('Polar','Standard') else .19)/s),99.99 if field=='Polar' else 99.94) for v in z]
 rgb=np.stack([u[2],u[1],u[0]],axis=-1)
 rgb[~np.isfinite(smooth(z[0],.19/s)+smooth(z[1],.19/s)+smooth(z[2],.19/s))]=.025
 img(field,rgb)
 for k,v in zip(keys,u):img(k,v,410)
 out=dict(keys=keys)
 # Independently readable, surface brightness samples in 10 by 10 blocks.
 for k,v in zip(keys,z):
  m=(n//10)*10
  block=v[:m,:m].reshape(m//10,10,m//10,10)
  means=np.nanmean(block,axis=(1,3))
  means[np.isfinite(block).mean(axis=(1,3))<.65]=np.nan
  np.save('grids/'+k+'-bin.npy',means)
 if field=='Pair':
  peaks=[]
  for sig in [.5,1,2]:
   for key,v in zip(keys,z):
    q=smooth(v,sig/s)
    xy=[]
    for cx,cy in [(0,33.19),(5.1,-34.3)]:
     ok=(np.hypot(x-cx,y-cy)<9)&np.isfinite(q)
     p=np.unravel_index(np.argmax(np.where(ok,q,-np.inf)),q.shape)
     xy.append([x[p],y[p],ra+x[p]/(3600*np.cos(np.deg2rad(dec))),dec+y[p]/3600,q[p]])
    sep=np.linalg.norm(np.diff(np.array(xy)[:,:2],axis=0))
    peaks.append(dict(id=key,sigma=sig,peaks=xy,sep=sep,kpc=sep*22000/206265))
  out['peaks']=peaks
 if field in ('Core','Bridge'):
  rows=[]
  for key,v in zip(keys,z):
   for lo,hi in [(0,2),(2,5),(5,10),(10,20),(20,40),(40,55)]:
    mask=(r>=lo)&(r<hi)
    med,frac=profile(v,mask)
    rows.append(dict(id=key,lo=lo,hi=hi,median=med if np.isfinite(med) else None,valid=frac,strict=float((np.load('grids/'+key+'.npz')['flag'][mask]==0).mean())))
  out['rings']=rows
  # Same sky mask at opposite positions. Compare east / west at same radius.
  sides=[]
  for sig in [.6,1.5]:
   V=[smooth(v,sig/s) for v in z]
   good=np.logical_and.reduce([np.isfinite(v) for v in V])
   for lo,hi in [(10,20),(20,40),(40,55)]:
    mask=(r>=lo)&(r<hi)&(x>abs(y))&good&good[::-1,::-1]
    for k,q in zip(keys,V):
     e=np.median(q[mask]);w=np.median(q[::-1,::-1][mask])
     floor=np.nanpercentile(q[r>54],10)
     ratios=[]
     for ang in np.arange(-45,45,15):
      az=np.rad2deg(np.arctan2(y,x));m=mask&(az>=ang)&(az<ang+15)
      ratios.append(np.median(q[m])/np.median(q[::-1,::-1][m]))
     sides.append(dict(id=k,sigma=sig,lo=lo,east=e,west=w,ratio=e/w,floor=floor,sub=(e-floor)/(w-floor),wedges=ratios))
  out['sides']=sides
 if field=='Spiral':
  rows=[]
  for sig in [.5,1.0]:
   V=[smooth(v,sig/s)[::20,::20] for v in z]
   for i,j in [(0,1),(1,2),(0,2)]:
    for shift in [-5,0,5]:
     A,B=V[i][:,5:-5],V[j][:,5+shift:V[j].shape[1]-5+shift]
     ok=np.isfinite(A+B)
     rows.append(dict(sigma=sig,bands=[bands[i],bands[j]],shift=shift*20*s,n=int(ok.sum()),rho=spearmanr(A[ok],B[ok]).statistic))
  out.update(ranks=rows,offset=SkyCoord(ra,dec,unit='deg').separation(SkyCoord(*a['nominal'],unit='deg')).arcsec)
 if field in ('Polar','Standard'):
  phot=[]
  for k,v in zip(keys,z):
   flag=np.load('grids/'+k+'.npz')['flag']
   c=(r<.7);h=np.nanmedian(v[(r>3)&(r<5)])
   weight=np.where(c,np.maximum(np.nan_to_num(v)-h,0),0)
   dx,dy=[np.sum(q*weight)/weight.sum() for q in (x,y)]
   # Same angular aperture centred at nominal sky position. Empirical blank noise.
   for radius in [1,1.5,2]:
    for b1,b2 in [(3,5),(4,6)]:
     def flux(ox,oy,source):
      dist=np.hypot(x-ox,y-oy)
      bg=np.nanmedian(source[(dist>b1)&(dist<b2)])
      p=dist<radius
      return np.nansum(source[p]-bg)*1e9*(s/206264.806)**2
     blank=np.array([flux(6*np.cos(i),6*np.sin(i),v) for i in np.arange(12)*np.pi/6])
     f=flux(0,0,v)
     phot.append(dict(id=k,dx=dx,dy=dy,r=radius,b=b1,mJy=f,strict=flux(0,0,np.where(flag==0,v,np.nan)),coverage=float(np.isfinite(v[r<radius]).mean()),strictFrac=float((flag[r<radius]==0).mean()),blankMAD=1.4826*np.median(abs(blank-np.median(blank)))))
  out.update(phot=phot)
 result[field]=out
calc('Pair',['F062','F158','F184'])
calc('Bridge',['F062','F158','F213','F146'])
calc('Core',['F062','F158','F213'])
calc('Spiral',['F560W','F1280W','F1500W'])
calc('Polar',['F770W','F1280W','F1500W','F1800W'])
calc('Standard',['F213']*3)
result['Standard']['keys']=result['Standard']['keys'][:1]
result['Standard']['phot']=result['Standard']['phot'][:6]
np.savez_compressed('out/blocks.npz',**{k:np.round(np.load('grids/'+k+'-bin.npy'),3).astype('f4') for k in sorted(meta)})
g=next(row for row in csv.DictReader(open('gaia24.csv')) if row['source_id']=='357457350520905216')
d=1000/float(g['parallax']);err=d*float(g['parallax_error'])/float(g['parallax'])
result['Polar'].update(gaia=g,pc=d,pcErr=err,span=(Time(meta['PolarF1800W']['end'])-Time(meta['PolarF770W']['start'])).sec/3600/2.057)
json.dump(result,open('out/images.json','w'),indent=1,default=float,allow_nan=False)
