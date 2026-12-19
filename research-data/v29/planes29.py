from disk29 import *
from scipy.ndimage import map_coordinates,gaussian_filter,zoom
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image,ImageDraw
import warnings
warnings.filterwarnings('ignore')
def images():
 arrays={}
 for p in sorted(raw.glob('*.meta')):
  r=json.loads(p.read_text());ra,dec=r['ra'],r['dec']
  name={'01783':'m','03435':'m','06555':'n','06827':'q','09622':'b'}[p.name[2:7]]+p.stem.split('f')[-1][:-1]
  with fits.open(p.with_suffix('.hdr')) as f:
   h=f[1];b=np.memmap(p.with_suffix('.sci'),mode='r',dtype='>f4',shape=(r['y1']-r['y0'],h.shape[1]))
   y,x=np.mgrid[-350:351,-350:351]*.08
   X,Y=WCS(h.header).world_to_pixel_values(ra-x/3600/np.cos(np.deg2rad(dec)),dec-y/3600)
   a=map_coordinates(b,[Y-r['y0'],X],order=1,cval=np.nan)
  arrays[name]=a
 for p in sorted(raw.glob('m*.npz')):
  b=np.load(p);a=np.where(b['mask']==0,b['z'],np.nan);arrays[p.stem]=a[400:1101,400:1101]
 return arrays
def stretch(b,k=.03):
 lo,hi=np.nanpercentile(b,[3,99.7]);return np.clip(np.arcsinh(np.nan_to_num((b-lo)/((hi-lo)*k)))/np.arcsinh(1/k),0,1)
def pic(a,n=384):return Image.fromarray(np.uint8(np.stack([stretch(x) for x in a],axis=2)*255)).resize((n,n),Image.Resampling.LANCZOS)
def display(ims,p,n=286,cols=3):
 a=Image.new('RGB',(n*cols,n*((len(ims)+cols-1)//cols)))
 for i,(k,v) in enumerate(ims.items()):
  ii=pic([v,v,v],n);ImageDraw.Draw(ii).text((8,8),k,font_size=16,fill='#e5f8cd',stroke_width=2,stroke_fill='#0a0d14')
  a.paste(ii,(i%cols*n,i//cols*n))
 a.save(p,quality=90)
def grid():
 ims=images()
 for tag in 'mnbq':
  panel={k:v for k,v in sorted(ims.items()) if k.startswith(tag)}
  for k,v in panel.items():print(k,round(np.isfinite(v).mean(),3),np.nanpercentile(v,[5,50,99]).round(2))
  if panel:display(panel,'raw/'+tag+'.jpg',295,3 if tag!='q' else 2)
 np.savez('raw/planes.npz',**ims)
if __name__=='__main__':grid()
