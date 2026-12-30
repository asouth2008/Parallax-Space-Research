"""Shared local grids use ICRS, east left, north up. Save only derived science."""
from align30 import *
from scipy.ndimage import gaussian_filter as gf, maximum_filter, median_filter
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
from astropy.time import Time
import sys
B=Path('base/extract')
def smooth(z,sd,cut=.8):
 w=gf(np.isfinite(z)*1.,sd)
 return np.where(w>=cut,gf(np.nan_to_num(z),sd)/w,np.nan)
def mad(a):return np.nanmedian(abs(a-np.nanmedian(a)))*1.4826
def save(ch,name,n=360,quality=85):
 pic(ch,n).save(O/'figures'/(name+'.webp'),method=6,quality=quality)
def sw(p,ra=None,dec=None,step=.08,n=350,wt=True,verbose=False):
 if isinstance(p,str):p=next(R.glob(p+'*.meta'))
 d=json.loads(p.read_text());ra=ra or d['ra'];dec=dec or d['dec']
 with fits.open(p.with_suffix('.hdr'))as f:
  h=f[1];w=WCS(h.header);nx=h.shape[1]
  x,y=w.world_to_pixel_values(*coords(ra,dec,n,step))
  def cut(ext):
   m=np.memmap(p.with_suffix(ext),mode='r',dtype='>f4',shape=(d['y1']-d['y0'],nx))
   return map_coordinates(m,[y-d['y0'],x],order=1,cval=np.nan)
  z=cut('.sci');weight=cut('.wht') if wt else np.ones_like(z);valid=np.isfinite(z+weight)&(weight>0)
  if verbose:print(p.stem,valid.mean(),np.nanmedian(weight),np.percentile(z[valid],[10,90]))
  return np.where(valid,z,np.nan),weight
def cal(p,n=350,strict=True):
 d=np.load(R/(p+'.npz'));s=slice(750-n,751+n)
 return np.where((d['mask'][s,s]&(0xffffffff if strict else 3))==0,d['z'][s,s],np.nan)
def survey():
 z={}
 for p in sorted(R.glob('jw*.meta')):
  key=p.stem[2:12]+p.stem.split('f')[-1]
  try:
   v,w=sw(p,wt=False,n=310);z[key]=v
   if not np.isfinite(v).any():print('no SCI',key)
  except Exception as e:print(key,str(e)[:60])
 for i in range(0,len(z),12):grid(dict(list(z.items())[i:i+12]),'survey'+str(i)+'.jpg',206,4)
 t={k:cal(k,220) for k in ['m062','m158','n062','n158'] if (R/(k+'.npz')).exists()}
 for band in ['062','087','158']:
  for p in sorted(R.glob('r01084*f'+band+'.npz')):
   if p.stem[7:9]!='15' and not p.stem.endswith('f158'):continue
   t[p.stem[6:8]+p.stem[17:25]+band]=cal(p.stem,135,False)
 if t:grid(t,'roman.jpg',178,4)
if __name__=='__main__':survey()
