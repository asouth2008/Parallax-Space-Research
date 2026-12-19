"""MIRI on a common sky grid. Native aperture sums + empirical comparison apertures."""
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
from PIL import Image
import numpy as np,json,warnings
warnings.filterwarnings('ignore')
g=np.genfromtxt('raw/ato.csv',delimiter=',',names=True,dtype=None,encoding='utf-8')
star=g[np.argmin(np.hypot((g['ra']-26.64894)*.65,g['dec']-49.24524))]
ra=star['ra']+star['pmra']*9.945/3.6e6/np.cos(np.deg2rad(star['dec']))
dec=star['dec']+star['pmdec']*9.945/3.6e6
def mad(y):return 1.4826*np.nanmedian(np.abs(y-np.nanmedian(y)))
out=Path('out')
store={};bands=[]
def run(wave):
 f=next(Path('raw').glob(f'jw09294*f{int(wave*100)}w_i2d.fits'))
 h=fits.open(f);hdr=h[1].header
 assert hdr['BUNIT']=='MJy/sr'
 a=h[1].data.copy();a[h['WHT'].data<=0]=np.nan
 w=WCS(hdr);x,y=map(float,w.world_to_pixel_values(ra,dec));s=3600*w.proj_plane_pixel_scales()[0].value
 print(f.name,x,y,s,hdr['PIXAR_SR'],h[0].header['DATE-BEG'])
 def sample(i,j,z):
  off=np.arange(-z,z+1);xx,yy=np.rint([i,j]).astype(int)
  return a[yy-z:yy+z+1,xx-z:xx+z+1],np.hypot(xx-i+off,yy-j+off[:,None])*s
 def aperture(i,j,r,ann=2.1):
  b,u=sample(i,j,37);bg=b[(u>ann)&(u<ann+1)]
  v=b[u<=r];return (v.sum()-np.median(bg)*len(v))*hdr['PIXAR_SR']*1e12
 q,u=sample(x,y,17);z=np.maximum(q-np.nanmedian(q),0)*(u<.83)
 j,i=np.indices(z.shape);xc=round(x)-17+(i*z).sum()/z.sum();yc=round(y)-17+(j*z).sum()/z.sum()
 east,north=(np.array(w.pixel_to_world_values(xc,yc))-[ra,dec])*[np.cos(np.deg2rad(dec))*3600,3600]
 # Non-overlapping source apertures, neighboring sky annuli can overlap.
 tests=[]
 for r in [.8,1.2,1.6]:
  blanks=np.array([aperture(x+i/s,y+j/s,r) for i in range(-16,17,4) for j in range(-16,17,4) if 5<np.hypot(i,j)<18])
  p=aperture(x,y,r);offset=aperture(xc,yc,r)
  tests.append(dict(radius=r,flux=round(p,3),sky=round(np.nanmedian(blanks),3),noise=round(mad(blanks),3),n=int(np.isfinite(blanks).sum()),recenter=round(offset,3),alt=round(aperture(x,y,r,2.8),3),higher=int((blanks>p).sum())))
 v,u=(np.indices((121,121))-60)*.08
 X,Y=w.world_to_pixel_values(ra-u/3600/np.cos(np.deg2rad(dec)),dec-v/3600)
 a2=map_coordinates(a,[Y,X],order=1)
 dist=np.hypot(u,v);b=a2-np.median(a2[(dist>2.1)&(dist<3.1)])
 smooth=gaussian_filter(b,np.sqrt(.85**2-(.034*wave)**2)/2.355/.08)
 scale=np.max(smooth[dist<.9])
 ap=smooth[dist<=1.2].sum()*(.08/206264.806)**2*1e12
 store[str(wave)]=a2
 for tag,img in [('m',smooth),('n',b)]:
  peak=np.max(img[dist<.9]);z=np.clip(.1+.9*np.arcsinh(img*60/peak)/np.arcsinh(60),0,1)
  rgb=np.stack([z**.93,z**1.15,np.sqrt(z)],axis=-1)
  Image.fromarray(np.uint8(255*rgb)).resize((484,484),Image.Resampling.LANCZOS).save(out/'figures'/(tag+str(wave)+'.jpg'),quality=86,optimize=True)
 t=dict(wave=wave,id=f.name,dx=round(east,4),dy=round(north,4),tests=tests,matched=round(float(ap),3))
 print(t);bands.append(t)
for wave in [7.7,12.8,15,18]:run(wave)
np.savez_compressed(out/'miri.npz',**store)
f=np.array([x['tests'][1]['flux'] for x in bands]);wave=np.array([x['wave'] for x in bands])
d=star['d']
for t,v,l in zip(bands,f,wave):
 t.update(rj=round(v/(f[0]*(7.7/l)**2),3),nulnu=round(4*np.pi*(d*3.085678e16)**2*2.99792458e14/l*v*1e-32/1e19,4))
print(star,ra,dec,[(x['rj'],x['nulnu']) for x in bands])
(out/'miri.json').write_text(json.dumps(dict(ra=ra,dec=dec,id=str(star['source_id']),d=round(d,3),lo=round(star['lo'],3),hi=round(star['hi'],3),bands=bands),allow_nan=False,default=float))
