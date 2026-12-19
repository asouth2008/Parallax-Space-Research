"""External redshift prediction for Paschen beta in GO 7457. Same on-source photons in c and o."""
import numpy as np,json,warnings
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
from astropy.cosmology import Planck18
warnings.filterwarnings('ignore')
ra,dec=20.42804,13.349469444444445
out=Path('out')
def extract(name,ap,field):
 f=fits.open(name)
 a=f[1].data.astype(float);h=f[1].header
 assert h['BUNIT']=='MJy/sr'
 a[(f['DQ'].data!=0)|(f['WMAP'].data<=0)]=np.nan
 w=WCS(h)
 a0,b0=(20.42641666666667,13.36563611111111) if 'o002' in str(name) else (ra,dec)
 x,y,z=w.world_to_pixel_values(a0,b0,5.80e-6)
 if field.startswith('sky'):
  from scipy.ndimage import distance_transform_edt,label
  mask=np.isfinite(a).mean(0)>.99
  m,n=label(mask);r=distance_transform_edt(mask)
  centers=[np.unravel_index((r*(m==k)).argmax(),r.shape) for k in range(1,n+1) if np.max(r*(m==k))>=10]
  assert len(centers)==4,centers
  y,x=centers[int(field[-1])-1]
  loc[field]=[float(t) for t in w.pixel_to_world_values(x,y,0)[:2]]
 j,i=np.indices(a.shape[1:]);r=np.hypot(i-x,j-y)*.13
 wave=w.pixel_to_world_values(x,y,np.arange(len(a)))[2]*1e6
 mask=r<ap
 b=a[:,mask];bg=np.nanmedian(a[:,(r>.78)&(r<1.22)],axis=1)
 f=(np.nanmean(b,axis=1)-bg)*mask.sum()*h['PIXAR_SR']*1e12
 f[np.isfinite(b).mean(1)<.9]=np.nan
 return wave,f
def line(p,f,k,width):
 v=abs(p-k);side=(v>.012)&(v<.026)&np.isfinite(f)
 inside=(v<=width)&np.isfinite(f)
 if side.sum()<20 or inside.sum()<int(1.8*width/.0008):return np.nan
 mod=np.polyfit(p[side]-k,f[side],1)
 return np.mean(f[inside]-np.polyval(mod,p[inside]-k))
rows=[];traces={};raw={};loc={}
for field in ('c1001','o001','sky1','sky2','sky3','sky4'):
 name=next(Path('raw').glob('jw07457-'+('o002' if field.startswith('sky') else field)+'*ch1*'))
 for ap in [.26,.39,.52]:
  p,f=extract(name,ap,field);key=field+'_'+str(ap)
  raw['wave']=p;raw[key]=f
  traces[key]=[[round(x,5),round(y,4)] for x,y in zip(p,f) if 5.72<x<5.87 and np.isfinite(y)]
  for redshift in [3.519,3.523]:
   for width in [.004,.008]:
    k=1.28216*(1+redshift)
    v=line(p,f,k,width)
    ctrl=np.array([line(p,f,l,width) for l in np.arange(5.693,6.29,.017) if abs(l-k)>.045])
    ctrl=ctrl[np.isfinite(ctrl)]
    med=np.median(ctrl);sigma=1.4826*np.median(abs(ctrl-med))
    rows.append([field,ap,redshift,width,round(k,6),round(v,4),round(sigma,4),len(ctrl),int((ctrl>=v).sum()),round(med,4)])
    if redshift==3.519 and width==.004:print(rows[-1])
np.savez_compressed(out/'channels.npz',**raw)
z=3.519
res=dict(sky=loc,traces=traces,rows=rows,ra=ra,dec=dec,pc=Planck18.comoving_distance(z).value*1e6,seconds=Planck18.lookback_time(z).to_value('s'),kpc=Planck18.kpc_proper_per_arcmin(z).value/60)
(out/'line.json').write_text(json.dumps(res,allow_nan=False))
