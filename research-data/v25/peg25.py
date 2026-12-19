"""Compare independent short- and long-wave NIRCam catalogs within a shared field."""
import numpy as np,json
from astropy.table import Table
from astropy.wcs import WCS
from astropy.io import fits
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates,gaussian_filter
from PIL import Image
from strips25 import digest
ra,dec=358.3124279166667,22.10241111111111
cos=np.cos(np.deg2rad(dec));p=Path('out')
records=[];src=[];products=[];pictures=[];tables=[]
def mad(a):return 1.4826*np.nanmedian(abs(a-np.nanmedian(a)))
def save(k,v):
 Image.fromarray(np.uint8(np.clip(v*255,0,255))).resize((640,640),Image.Resampling.LANCZOS).save(p/'figures'/('peg'+k+'.jpg'),quality=86,optimize=True)
for b in ['f115w','f277w']:
 r=json.load(open('work/'+b+'.json'))
 h=fits.open('work/'+b+'.head');a=h[1];w=WCS(a.header)
 v=np.memmap('work/'+b+'.sci',mode='r',dtype='>f4',shape=(r['y1']-r['y0'],a.shape[1]))
 # Trim a generous interior. Smooth before resampling, for display only.
 c=v.shape[1]//2;W=v.shape[0]//2
 z=np.array(v[:,c-W:c+W],dtype='f4')
 step=a.header['CDELT1']*3600
 yy,xx=(np.indices((1001,1001))-500)*.12
 x,y=w.world_to_pixel_values(ra-xx/(3600*cos),dec-yy/3600)
 u=[y-r['y0'],x-c+W]
 grid=map_coordinates(z,u,order=1,cval=np.nan)
 delta=grid-np.roll(grid,1,axis=1)
 z-=np.nanmedian(z[:,::4],axis=1)[:,None]
 smooth=map_coordinates(gaussian_filter(np.nan_to_num(z),.054/step),u,order=1,cval=np.nan)
 med=np.nanmedian(smooth);noise=mad(smooth)
 picture=np.clip(.055+.215*np.arcsinh((smooth-med)/(noise*1.8)),0,1)
 save(b,picture);pictures.append(picture)
 cat=Path('raw')/r['id'].replace('i2d.fits','cat.ecsv')
 t=Table.read(cat);tables.append(t);cc=t['sky_centroid']
 xy=np.column_stack([(cc.ra.deg-ra)*3600*cos,(cc.dec.deg-dec)*3600]);src.append(xy)
 rad=np.hypot(xx,yy)
 rows=[]
 for lo,hi in [(0,30),(30,60),(0,20),(20,40)]:
  q=(rad>=lo)&(rad<hi)
  rows.append(dict(lo=lo,hi=hi,coverage=np.isfinite(grid[q]).mean(),noise=mad(delta[q])/np.sqrt(2)))
 offset=[]
 for (east,north),flag,mag in zip(xy,t['is_extended'],t['aper_total_abmag']):
  if flag or not np.isfinite(mag) or mag>24 or np.hypot(east,north)>56:continue
  sx=500-east/.12;sy=500-north/.12;xx0,yy0=round(sx),round(sy)
  box=smooth[yy0-2:yy0+3,xx0-2:xx0+3]
  if not np.isfinite(box).all():continue
  iy,ix=np.unravel_index(np.argmax(box),box.shape)
  offset.append(.12*np.hypot(xx0+ix-2-sx,yy0+iy-2-sy))
 records.append(dict(band=b,n=len(t),regions=rows,nCheck=len(offset),medOff=np.median(offset),p90=np.percentile(offset,90)))
 products.append(r)
 products.append(dict(**{k:r[k] for k in ['start','end','filter','program','context','pipeline']},created=str(t.meta['date']),id=cat.name,url=r['url'].replace('i2d.fits','cat.ecsv'),sha256=digest(cat),bytes=cat.stat().st_size))
A,B=tables;u,v=src
save('color',np.stack([pictures[1],(pictures[0]+pictures[1])/2,pictures[0]],axis=-1))
def match(U,limit):
 d,j=cKDTree(v).query(U);good=(d<limit)&(cKDTree(U).query(v)[1][j]==np.arange(len(U)))
 return d,j,good
d,j,ok=match(u,.09)
r=np.linalg.norm(u,axis=1);m=np.array(A['aper_total_abmag']);n=np.array(B['aper_total_abmag'][j])
fin=np.isfinite(m+n);col=m-n
pairs=[]
for i in np.where(ok&fin&(r<60))[0]:
 pairs.append(dict(f115=int(A['label'][i]),f277=int(B['label'][j[i]]),x=u[i,0],y=u[i,1],offset=d[i],m115=m[i],m277=n[i],color=col[i],extended=bool(A['is_extended'][i])))
rows=[]
for lim in [.05,.09,.15]:
 _,ix,matched=match(u,lim)
 color=m-np.array(B['aper_total_abmag'][ix])
 for rad in [20,30]:
  for key,mask in [('all',np.isfinite(color)),('blue',color<0),('red',color>=0),('bright',m<23.5)]:
   eligible=mask&matched&np.isfinite(color)
   inner=int((eligible&(r<rad)).sum());outer=int((eligible&(r>=rad)&(r<rad*2)).sum())
   rows.append(dict(limit=lim,r=rad,cut=key,inner=inner,outer=outer,excess=inner-outer/3,sigma=np.sqrt(inner+outer/9)))
res=dict(ra=ra,dec=dec,pc=915000,records=records,pairs=pairs,rows=rows,matches=int(ok.sum()),median=np.median(d[ok]),shifted=[int(match(u+[x,0],.09)[2].sum()) for x in [-2,2]],products=products)
(p/'peg.json').write_text(json.dumps(res,default=float,allow_nan=False,separators=(',',':')))
print(records,rows[12:16],len(pairs),res['shifted'])
