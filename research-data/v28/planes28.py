"""Build local, north-up tangent planes for comparison. No science uses displayed JPEG counts."""
from limb28 import *
from scipy.ndimage import gaussian_filter,zoom
from PIL import Image,ImageDraw
from numpy.lib.format import open_memmap
def grid(tag,ra,dec):
 s=.04;n=850;xx,yy=np.meshgrid(np.arange(-n,n+1)*s,np.arange(-n,n+1)*s)
 for k in sorted(Path('raw').glob('*.meta')):
  meta=json.loads(k.read_text())
  if abs(meta['ra']-ra)>.002:continue
  f=fits.open(k.with_suffix('.hdr'));a=f[1]
  b=np.memmap(k.with_suffix('.sci'),mode='r',dtype='>f4',shape=(meta['y1']-meta['y0'],a.shape[1]))
  x,y=WCS(a.header).world_to_pixel_values(ra-xx/3600/np.cos(np.deg2rad(dec)),dec-yy/3600)
  im=map_coordinates(b,[y-meta['y0'],x],order=1,cval=np.nan)
  name=tag+k.stem[-4:-1];print(name,np.nanpercentile(im,[5,50,98,99.999]))
  np.save('raw/'+name+'.npy',im)
 for k in sorted(Path('raw').glob(tag[0]+'[12]*.npz')):
  d=np.load(k)
  v=np.where(d['mask']==0,d['z'],np.nan)
  im=map_coordinates(v,[750+yy/.08,750+xx/.08],order=1,cval=np.nan)
  print(k.stem,np.nanpercentile(im,[5,50,98,99.999]));np.save('raw/'+k.stem+'.npy',im)
def stretch(b,k=.04):
 lo,hi=np.nanpercentile(b,[3,99.8]);return np.clip(np.arcsinh(np.nan_to_num((b-lo)/((hi-lo)*k)))/np.arcsinh(1/k),0,1)
def color(a,b,c):return Image.fromarray(np.uint8(np.stack([a,b,c],axis=2)*255))
def thumb(a,n=476):return a.resize((n,n),Image.Resampling.LANCZOS)
def tiles(images,n=388):
 a=Image.new('RGB',(n*2,n*((len(images)+1)//2)))
 for i,(key,b) in enumerate(images.items()):
  img=thumb(b,n);ImageDraw.Draw(img).text((12,9),key,fill='#f5ddbb',font_size=16)
  a.paste(img,(n*(i%2),n*(i//2)))
 return a
def previews():
 panels={}
 for stem in 'oj162 oj182 oj212 oj470 o1580 o2130 cj187 cj470 c1580 c2130'.split():
  a=stretch(np.load('raw/'+stem+'.npy'));panels[stem]=color(a,a,a)
 tiles(panels).save('raw/overview.jpg',quality=90)
 panels={}
 for name in 'oj162 oj182 o1580 o1581'.split():
  im=np.load('raw/'+name+'.npy')[710:991,710:991]
  a=stretch(im);panels[name]=color(a,a,a)
 tiles(panels).save('raw/detail.jpg',quality=92)
 panels={}
 for key in ['LS','PS']:
  t=np.load('raw/optical.npz');a,b,c=[np.flipud(t[key+j]) if False else t[key+j] for j in ('grz' if key=='LS' else 'gri')]
  panels[key]=color(*[stretch(p,.11) for p in [c,b,a]])
 a=fits.getdata('raw/abell.fits');panels['Abell region']=color(*[stretch(np.flipud(p),.06) for p in a[::-1]])
 p=stretch(np.flipud(fits.getdata('raw/oriy.fits')));panels['PS1 Orion']=color(p,p,p)
 tiles(panels).save('raw/broad.jpg',quality=90)
if __name__=='__main__':
 grid('oj',83.80565,-5.34855);grid('cj',159.213,-58.624);previews()
