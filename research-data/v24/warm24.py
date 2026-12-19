"""Native detector control, fixed sky location and subpixel aperture integration."""
import asdf,json,numpy as np,glob,os
from PIL import Image
from roman_datamodels.dqflags import pixel
s=json.load(open('out/series.json'));q=s['outlier']; rows=[];ims=[]
for p in sorted(glob.glob('raw/r01098*asdf')):
 with asdf.open(p,memmap=True) as f:
  d=f['roman'];m=d['meta'];x,y=map(float,m['wcs'].invert(q['ra'],q['dec']))
  i,j=round(x),round(y);sl=np.s_[j-17:j+18,i-17:i+18]
  im=np.array(d['data'][sl],float);dq=np.array(d['dq'][sl],int)
  yy,xx=np.indices(im.shape);xx=xx+i-17-x;yy=yy+j-17-y
  r=np.hypot(xx,yy);ok=np.isfinite(im)&((dq&3)==0)
  sky=np.median(im[ok&(r>9)&(r<15)])
  ph=m['photometry'];v=(im-sky)*ph['conversion_megajanskys']*ph['pixel_area']*1e15
  warm=(dq&pixel.WARM.value)!=0
  frow=dict(id=os.path.basename(p),x=x,y=y,created=m['file_date'].isot,conv=ph['conversion_megajanskys'],sr=ph['pixel_area'],start=m['exposure']['start_time'].isot,end=m['exposure']['end_time'].isot,
      nearestWarm=float(r[warm].min()) if warm.any() else None)
  for rad in [2,4,6]:
   weights=sum((np.hypot(xx+u,yy+w)<rad)*.01 for u in np.arange(-.45,.5,.1) for w in np.arange(-.45,.5,.1))
   for label,use in [('flux',ok),('noWarm',ok&~warm),('zeroDQ',ok&(dq==0))]:
    frow[label+str(rad)]=np.sum(v[use]*weights[use])
  rows.append(frow)
  u=np.repeat(np.clip(np.arcsinh(np.nan_to_num(v)/40)/6,0,1)[:,:,None],3,axis=-1)
  u[warm]=[1,.42,.23]
  ims.append(u)
im=Image.fromarray((np.hstack(ims)*255).astype('uint8')).resize((630,210),Image.Resampling.NEAREST)
im.save('out/figures/Warm.png')
json.dump(rows,open('out/warm.json','w'),indent=1)
print(rows)
