"""Apply the fixed Dec 6-11 model to intervening frames without updating parameters."""
from pathlib import Path
import pandas as pd, numpy as np, cv2,json,base64
from astropy.coordinates import get_body_barycentric,SkyCoord
from astropy.constants import R_sun
from astropy.time import Time
from astropy import units as u
from scipy.stats import linregress
from datetime import datetime
pole=SkyCoord(286.13,63.87,unit='deg').cartesian.xyz.value
f=pd.read_csv('records/solar_frames.csv').iloc[-1]
e0=f[['ex','ey','ez']].values.astype(float)
tracks=pd.read_csv('records/spot_tracks.csv')
def projection(dt,label):
 m=tracks[tracks.track==label]
 fit=linregress(m.day,m.sidereal_deg)
 ln=fit.intercept+fit.slope*(m.day.iloc[-1]+dt.jd-f.jd)-m.observer_deg.iloc[-1]
 v=(get_body_barycentric('earth',dt)-get_body_barycentric('sun',dt)).xyz.to_value(u.km)
 D=np.linalg.norm(v);v/=D
 B=np.arcsin(v@pole);e=v-(v@pole)*pole;e/=np.linalg.norm(e)
 t=np.arctan2(pole@np.cross(e0,e),e0@e)
 phi,L=np.radians(m.latitude.mean()),np.radians(ln)-t
 x=np.cos(phi)*np.sin(L);y=np.sin(phi)*np.cos(B)-np.cos(phi)*np.cos(L)*np.sin(B)
 z=np.sin(phi)*np.sin(B)+np.cos(phi)*np.cos(L)*np.cos(B)
 eps=R_sun.to_value(u.km)/D
 return np.array([x,-y])*np.sqrt(1-eps*eps)/(1-eps*z)
for r in pd.read_csv('records/solar_prediction.csv').itertuples():
 assert np.linalg.norm(projection(Time(r.stamp),r.track)-[r.fx,r.fy])<1e-6
P=Path('assets')
rows=[];frames=[];spots=[]
for fp in sorted(Path('par').glob('202612*1024_HMII.jpg')):
 if fp.name[:15] not in '20261211_155238 20261211_195238 20261211_235238 20261212_015238 20261212_035238'.split():continue
 a=cv2.imread(str(fp),0);stamp=fp.name[:15]
 t=Time(datetime.strptime(stamp,'%Y%m%d_%H%M%S'))
 assert f.jd<t.jd<Time('2026-12-12T12:10:38').jd
 p=max(cv2.findContours(np.uint8(a>20),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
 (x,y),(w,h),_=cv2.fitEllipse(p);R=(w+h)/4
 bg=cv2.GaussianBlur(a,(0,0),12);yy,xx=np.indices(a.shape)
 frames.append(dict(stamp=stamp,file=fp.name,utc=t.isot[:19],cx=x,cy=y,radius=R,elapsed_hr=(t.jd-f.jd)*24,url=fp.with_suffix('.jpg.url').read_text()))
 (P/('check'+stamp)).write_text(json.dumps('data:image/jpeg;base64,'+base64.b64encode(fp.read_bytes()).decode()))
 for cut in [.62,.55,.69]:
  mask=np.uint8(a<bg*cut);mask[(xx-x)**2+(yy-y)**2>(.975*R)**2]=0
  n,_,st,cent=cv2.connectedComponentsWithStats(mask)
  valid=np.where((st[:,4]>=4)&(np.arange(n)>0))[0]
  for i in valid:spots.append(dict(stamp=stamp,cut=cut,x=cent[i,0],y=cent[i,1],area=st[i,4]))
  for label in ['Dec A','Dec B']:
   pred=np.array([x,y])+R*projection(t,label)
   dist=np.linalg.norm(cent[valid]-pred,axis=1)
   k=valid[np.argmin(dist)];best=dist.min()
   count=sum(dist<=7);accepted=count==1
   offset_hits=[np.min(np.linalg.norm(cent[valid]-pred-[0,ds],axis=1))<=7 for ds in [-30,30]]
   rows.append(dict(stamp=stamp,track=label,cut=cut,px=pred[0],py=pred[1],nearest_x=cent[k,0],nearest_y=cent[k,1],area=st[k,4],miss=best,count7=count,status='matched' if accepted else 'multiple' if count else 'unmatched',controls=sum(offset_hits)))
out={}
for k,q in [('frames',frames),('scores',rows),('spots',spots)]:
 a=pd.DataFrame(q);a.to_csv('records/solar_test_'+k+'.csv',index=False)
 out[k]=json.loads(a.to_json(orient='records',double_precision=6))
(P/'solarchecks').write_text(json.dumps(out,separators=(',',':')))
print(pd.DataFrame(rows).query('cut==.62').round(2).to_string(index=False))
print(pd.DataFrame(rows).groupby(['track','cut','status']).size())
