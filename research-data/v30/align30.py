"""Geometrically co-register MAST images and the PAWS moment map. No cube."""
from fetch30 import *
import numpy as np,io,gzip,warnings
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.signal import fftconvolve
from PIL import Image,ImageDraw,ImageFont
warnings.filterwarnings('ignore')
def dump(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,allow_nan=False,default=float,separators=(',',':')))
def table(n,rows):
 with (O/n).open('w') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
def pic(ch,n=380):
 def scale(z):
  a,b=np.nanpercentile(z,[2,99.55])
  return np.clip(np.nan_to_num(np.arcsinh(24*(z-a)/(b-a))/np.arcsinh(24)),0,1)
 return Image.fromarray(np.uint8(255*np.stack([scale(z) for z in ch],axis=-1))).resize((n,n),Image.Resampling.LANCZOS)
def grid(rows,p,n=225,cols=3):
 img=Image.new('RGB',(n*cols,n*((len(rows)+cols-1)//cols)))
 for i,(k,a) in enumerate(rows.items()):
  t=pic([a]*3,n);ImageDraw.Draw(t).text((5,5),k,font_size=15,stroke_width=2,stroke_fill='black')
  img.paste(t,(n*(i%cols),n*(i//cols)))
 img.save(R/p,quality=92)
def coords(x,y,width=350,step=.08):
 j,i=np.mgrid[-width:width+1,-width:width+1]*step
 return x-i/(3600*np.cos(np.deg2rad(y))),y-j/3600
def webb(p,scale=.08,n=350):
 d=json.loads(p.read_text())
 with fits.open(p.with_suffix('.hdr')) as f:
  h=f[1];w=WCS(h.header);nx=h.shape[1]
  if p.name.startswith('hst'):d.update(ra=202.918,dec=36.46999,y1=d['y0']+251)
  raw=np.memmap(p.with_suffix('.sci'),mode='r',dtype='>f4',shape=(d['y1']-d['y0'],nx))
  x,y=w.world_to_pixel_values(*coords(d['ra'],d['dec'],n,scale))
  out=map_coordinates(raw,[y-d['y0'],x],order=1,cval=np.nan)
 return out
def paws():
 b=gzip.decompress((R/'co.fits.gz').read_bytes())
 # GILDAS includes BLANK=NAN, invalid on floating point FITS. Strip only the offending card in memory.
 i=b.index(b'BLANK   =');assert b'NAN' in b[i:i+80]
 a,h=fits.getdata(io.BytesIO(b[:i]+b' '*80+b[i+80:]),header=True)
 w=WCS(h);assert a.shape==(601,935) and h['BUNIT'].strip()=='K.KM/S'
 x,y=w.world_to_pixel_values(*coords(202.469,47.195))
 c,d=w.pixel_to_world_values(x,y);ref=coords(202.469,47.195)
 err=np.max(np.hypot((c-ref[0])*.68,d-ref[1]))*3600
 assert err<1.e-5 and x.min()>0 and x.max()<934 and y.min()>0 and y.max()<600
 u,v=w.world_to_pixel_values(202.467038,47.201333)
 print('CO marker pixels zero-based',u,v,'closure',err,'beam',h['BMAJ']*3600,h['BMIN']*3600,h['BPA'])
 mask=map_coordinates((a>0).astype(float),[y,x],order=1)
 z=map_coordinates(a.astype(float),[y,x],order=1)
 print('CO valid',np.mean(mask>.999),np.percentile(z,[0,10,50,90,100]))
 return z,mask
def maps():
 Z={}
 for f in ['062','158','213']:
  a=np.load(R/('m'+f+'.npz'))
  Z['r'+f]=np.where(a['mask']==0,a['z'],np.nan)[400:1101,400:1101]
 for p in sorted(R.glob('jw0[13]*.meta')):
  k=p.stem.split('f')[-1][:-1];Z['w'+k]=webb(p)
 Z['co'],Z['detect']=paws()
 for k,q in Z.items():print(k,np.round(np.nanpercentile(q,[1,50,99]),3),np.isfinite(q).mean().round(4))
 grid(Z,'field.jpg')
 np.savez(R/'planes30.npz',**Z)
def match(z,width,major=1.16,psf=1.):
 # Gaussian equivalents. Convolve each band to a common circular target.
 b={}
 for k,base in zip(['r062','r158','r213','w115','w187','w300','w770','w1130','w2100'],[.10,.16,.21,.05,.07,.10,.27,.38,.68]):
  if k not in z:continue
  v=z[k].astype(float);sigma=np.sqrt(width**2-(psf*base)**2)/(.08*2.35482)
  m=np.isfinite(v);c=gaussian_filter(m*1.,sigma)
  b[k]=np.where(c>=.80,gaussian_filter(np.nan_to_num(v),sigma)/c,np.nan)
 # Positive east is left, north up, in our pixel system. Rotation by beam PA east of north.
 t=np.deg2rad(73);p=np.ceil(width*2/.08);y,x=np.mgrid[-p:p+1,-p:p+1]*.08
 u=x*np.sin(t)+y*np.cos(t);v=x*np.cos(t)-y*np.sin(t)
 a=np.exp(-4*np.log(2)*(u*u/(width**2-major**2)+v*v/(width**2-.97**2)));a/=a.sum()
 support=fftconvolve(z['detect'],a,mode='same');co=fftconvolve(z['co'],a,mode='same')
 b['co']=co/np.maximum(1.e-8,support);b['p']=support;b['zero']=co
 return b
if __name__=='__main__':maps()
