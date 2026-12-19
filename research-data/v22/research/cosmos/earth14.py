from fetch14 import *
from skynodes import *
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq,minimize_scalar
from astropy.coordinates import get_sun,ITRS,GCRS,SkyCoord
from astropy.utils import iers
iers.conf.auto_download=False
iers.conf.auto_max_age=None
def run():
 q=pd.read_csv(R/'sky_passages.csv').query('body=="Jupiter"').iloc[0]
 h=pd.read_csv(R/'horizons_jupiter.csv')
 idx=np.arange(181);t=Time('2027-12-07T04:00:00')+idx*u.min
 def v(c):return c.transform_to(ITRS(obstime=t)).cartesian.xyz.value.T
 sun=v(get_sun(t));jup=v(SkyCoord(h.ra.to_numpy()*u.deg,h.dec.to_numpy()*u.deg,frame=GCRS(obstime=t)))
 sun/=np.linalg.norm(sun,axis=1)[:,None]
 vec=pd.DataFrame(np.c_[sun,jup],columns=['sx','sy','sz','jx','jy','jz']);vec['minute']=idx
 save('earth_vectors',vec)
 out=[];details=[]
 for name,lon,lat,z in sites:
  txt=(P/(name+'.txt')).read_text()
  a=np.array([l.split(',') for l in txt.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()])
  ra,de,az,alt,eq=a[:,3:8].astype(float).T;eq/=2
  east=(ra-q.ra)*3600*np.cos(np.radians(q.dec));north=(de-q.dec)*3600
  x,y=np.radians([lon,lat]);normal=[np.cos(x)*np.cos(y),np.sin(x)*np.cos(y),np.sin(y)]
  el=lambda r:np.degrees(np.arcsin(r@normal))
  solar=el(sun)
  cs=CubicSpline(idx,np.c_[east,north,eq,alt,solar])
  sep=lambda m:np.linalg.norm(cs(m)[:2]);c=minimize_scalar(sep,bounds=(0,180),method='bounded').x
  def roots(r):
   fun=lambda m:sep(m)-r*cs(m)[2]
   return (brentq(fun,0,c),brentq(fun,c,180))
  i,j=roots(1);l,r=roots(66854/71492)
  err=np.max(abs(el(jup)-alt))
  out.append(dict(site=name,lon=lon,lat=lat,km=z,in_eq=i,in_polar=l,closest=c,out_polar=r,out_eq=j,separation=sep(c),alt=cs(c)[3],sun=cs(c)[4],start_alt=cs(i)[3],end_alt=cs(j)[3],alt_map_error=err,dark_minutes=int(((alt>0)&(solar<-18)&(idx>=l)&(idx<=r)).sum())))
  details.append(pd.DataFrame(dict(site=name,minute=idx,altitude=alt,azimuth=az,east=east,north=north,radius=eq,solar=solar)))
 df=pd.DataFrame(out);logs=pd.concat(details).round(7)
 print(df.round(2).to_string(index=False));save('jupiter_sites',df);save('site_tracks',logs)
 earth=jpg(cv2.resize(cv2.imread('raw/earth_daymap.jpg'),(960,480),interpolation=cv2.INTER_AREA))
 pack('local14',dict(sites=compact(df),vectors=compact(vec),tracks=compact(logs[['altitude','solar','east','north','radius']],4),earth=earth))
if __name__=='__main__':run()
