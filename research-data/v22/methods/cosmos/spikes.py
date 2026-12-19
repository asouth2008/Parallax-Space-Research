from binary import *
from astropy.io import fits
from astropy.wcs import WCS
from astropy.stats import mad_std
from scipy.ndimage import gaussian_filter1d,gaussian_filter,map_coordinates
from scipy.signal import find_peaks
import cv2,hashlib,base64,warnings
warnings.filterwarnings('ignore')
def pack(n,o):Path('assets/'+n).write_text(json.dumps(o,separators=(',',':'),allow_nan=False))
def jpg(im,q=87):return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',np.clip(im,0,255).astype('uint8'),[cv2.IMWRITE_JPEG_QUALITY,q])[1]).decode()
def peaks(buf,c,r,sc,lo,hi,side=0):
 ix=np.arange(buf.shape[1]);ix=ix[abs(ix-r)*sc<31]
 y=(np.arange(len(buf))-c)*sc
 u=buf[(abs(y)>lo)&(abs(y)<hi)&((side*y>=0))].astype(float)
 high=u-gaussian_filter1d(u,6/sc,axis=1)
 pr=np.median(high[:,ix],axis=0)
 pk=find_peaks(pr,distance=9/sc)[0];pk=pk[np.argsort(-pr[pk])[:2]]
 xy=[]
 for k in pk:
  delta=np.clip((pr[k-1]-pr[k+1])/(pr[k-1]+pr[k+1]-2*pr[k])*.5,-.5,.5)
  xy.append(float(ix[k]+delta))
 if len(xy)<2:return np.array([np.nan,np.nan])
 return np.sort(xy)[::-1]
def rel(w,x,y):
 s=SkyCoord(*w.pixel_to_world_values(x,y),unit='deg')
 return np.array([v.arcsec for v in s[0].spherical_offsets_to(s[1])])
def photo(f,x,y,size,sc):
 t=np.linspace(-132,132,size);u,v=np.meshgrid(t/sc,-t/sc)
 pix=map_coordinates(f.astype(float),[v+y,u+x],order=1)
 return jpg((pix-np.percentile(pix,4))*242/(np.percentile(pix,99.7)-np.percentile(pix,4))+5),jpg(70+60*np.arcsinh((pix-gaussian_filter(pix,9))/(np.median(abs(pix-gaussian_filter(pix,9)))*1.8)))
def spikes():
 src=pd.read_csv('records/plate_sources.csv').query('star==5217');p=pd.read_csv('records/plate_centers.csv')
 s=src.iloc[0];grid=WCS(naxis=2);grid.wcs.crpix=[316.5,316.5];grid.wcs.crval=[s.center_ra,s.center_dec];grid.wcs.cdelt=[-1.18/3600,1.18/3600];grid.wcs.ctype=['RA---TAN','DEC--TAN']
 out=[];frames=[];o=b[b.id==5217].iloc[0]
 for row in src.itertuples():
  f,h=fits.getdata('par/'+row.key+'.fits',header=True);w=WCS(h)
  q=p[(p.key==row.key)&(p.threshold==7)]
  xx,yy=w.world_to_pixel_values(*grid.pixel_to_world_values(q.px,q.py))
  cx,cy=xx.mean(),yy.mean();sc=abs(w.pixel_scale_matrix[0,0])*3600
  ref=state(o,Time(row.jyear,format='jyear').byear)[:2]
  raw,fil=photo(f,cx,cy,416,sc)
  for lo,hi,side in [(60,145,0),(60,145,-1),(60,145,1),(55,115,0),(75,165,0)]:
   x=peaks(f,cy,cx,sc,lo,hi,side);y=peaks(f.T,cx,cy,sc,lo,hi,side)
   r=rel(w,x,y);rho=np.linalg.norm(r);pa=np.degrees(np.arctan2(*r))%360
   out.append(dict(key=row.key,date=h['DATE-OBS'][:10],year=row.jyear,lo=lo,hi=hi,side=side,x1=x[0],x2=x[1],y1=y[0],y2=y[1],east=r[0],north=r[1],rho=rho,pa=pa,ref_e=ref[0],ref_n=ref[1],model_sep=np.linalg.norm(ref),residual=np.linalg.norm(r-ref),scale=sc))
   if lo==60 and side==0:
    frames.append(dict(key=row.key,raw=raw,fil=fil,x=((x-cx)*sc).tolist(),y=((cy-y)*sc).tolist()))
 d=pd.DataFrame(out);save('spike_tests',d);print(d[['key','lo','hi','side','east','north','rho','pa','model_sep','residual']].round(2).to_string(index=False))
 pack('spikes',dict(frames=frames,results=json.loads(d.to_json(orient='records',double_precision=5))))
if __name__=='__main__':spikes()
