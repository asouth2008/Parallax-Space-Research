import numpy as np,pandas as pd,cv2,json,base64
from pathlib import Path
from astropy.coordinates import get_body_barycentric,SkyCoord
from astropy.constants import c,R_sun
from astropy.time import Time
from astropy import units as u
from scipy.stats import linregress
from datetime import datetime,timedelta
P=Path('assets')
axis=SkyCoord(286.13,63.87,unit='deg').cartesian.xyz.value
groups={'Dec A':('202612',6,[(287,549),(394,550),(509,549),(624,547),(730,545),(824,545)]),
 'Dec B':('202612',6,[(220,613),(312,613),(415,612),(522,613),(630,615),(731,608)]),
 'May A':('202405',3,[(343,425),(453,422),(564,419),(669,423),(763,428),(846,433),(912,437)]),
 'May B':('202405',6,[(177,284),(242,280),(320,277),(407,275),(500,275),(594,274),(683,277),(763,280)]),
 'May C':('202405',2,[(394,282),(499,275),(592,277),(687,282),(784,292),(855,298)])}
frames={};catalog={};allspots=[]
for f in sorted(Path('sol').glob('*.jpg')):
 a=cv2.imread(str(f),0);stamp=f.name[:8];t=datetime.strptime(f.name[:15],'%Y%m%d_%H%M%S')
 jd=Time(t);earth=(get_body_barycentric('earth',jd)-get_body_barycentric('sun',jd)).xyz.to_value(u.km)
 dist=np.linalg.norm(earth);earth/=dist
 b0=np.arcsin(earth@axis);equ=earth-(earth@axis)*axis;equ/=np.linalg.norm(equ)
 p=max(cv2.findContours(np.uint8(a>20),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
 (x,y),(w,h),_=cv2.fitEllipse(p);R=(w+h)/4
 frames[stamp]=dict(file=f.name,observed=t.isoformat(),jd=jd.jd,cx=x,cy=y,radius=R,b0=np.degrees(b0),observer_km=dist,center_s=dist/c.to_value(u.km/u.s),ex=equ[0],ey=equ[1],ez=equ[2])
 (P/('sun'+stamp)).write_text(json.dumps('data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode()))
 bg=cv2.GaussianBlur(a,(0,0),12);yy,xx=np.indices(a.shape)
 for cut in [.55,.62,.69]:
  mask=np.uint8(a<bg*cut);mask[(xx-x)**2+(yy-y)**2>(.975*R)**2]=0
  n,_,st,cent=cv2.connectedComponentsWithStats(mask)
  spots=[]
  for i in range(1,n):
   if st[i,4]<4:continue
   spot=dict(stamp=stamp,cut=cut,x=cent[i,0],y=cent[i,1],area=int(st[i,4]));spots.append(spot);allspots.append(spot)
  catalog[stamp,cut]=spots
def direction(f):return np.array([f['ex'],f['ey'],f['ez']])
def observe(f,x,y,dr):
 # Finite-distance intersection of the line of sight with a sphere, tangent limb used to set pixel scale.
 D=f['observer_km'];R=R_sun.to_value(u.km);eps=R/D
 X=(x-f['cx'])/(f['radius']+dr);Y=(f['cy']-y)/(f['radius']+dr)
 r=np.hypot(X,Y);beta=np.arctan(r*eps/np.sqrt(1-eps*eps));rho=np.arcsin(np.sin(beta)/eps)-beta
 z=np.cos(rho);X*=np.sin(rho)/r;Y*=np.sin(rho)/r;B=np.radians(f['b0'])
 lat=np.arcsin(Y*np.cos(B)+z*np.sin(B));lon=np.arctan2(X,z*np.cos(B)-Y*np.sin(B))
 delay=np.sqrt(D*D-2*D*R*z+R*R)/c.to_value(u.km/u.s)
 return np.degrees(lat),np.degrees(lon),delay
def project(f,longitude,latitude):
 phi,l,b=np.radians([latitude,longitude,f['b0']]);eps=R_sun.to_value(u.km)/f['observer_km']
 x=np.cos(phi)*np.sin(l);y=np.sin(phi)*np.cos(b)-np.cos(phi)*np.cos(l)*np.sin(b)
 z=np.sin(phi)*np.sin(b)+np.cos(phi)*np.cos(l)*np.cos(b)
 scale=f['radius']*np.sqrt(1-eps**2)/(1-eps*z)
 return f['cx']+scale*x,f['cy']-scale*y
tracks=[];tests=[]
for name,(mo,start,seeds) in groups.items():
 for cut in [.62,.55,.69]:
  for dr in [0,-2,2]:
   rows=[]
   for j,(ax,ay) in enumerate(seeds):
    stamp=mo+str(start+j).zfill(2);f=frames[stamp]
    pool=catalog[stamp,cut];s=min(pool,key=lambda s:np.hypot(s['x']-ax,s['y']-ay))
    if np.hypot(s['x']-ax,s['y']-ay)>7:continue
    lat,lon,delay=observe(f,s['x'],s['y'],dr)
    if j==0:e0=direction(f)
    e=direction(f);el=np.degrees(np.arctan2(axis@np.cross(e0,e),e0@e))
    emission=datetime.fromisoformat(f['observed'])-timedelta(seconds=delay)
    rows.append(dict(**s,track=name,latitude=lat,central_deg=lon,sidereal_deg=lon+el,observer_deg=el,delay_s=delay,emission=emission.isoformat(timespec='seconds'),emit_jd=f['jd']-delay/86400))
   if len(rows)<len(seeds):continue
   t=pd.DataFrame(rows);t['day']=t.emit_jd-t.emit_jd.iloc[0]
   fit=linregress(t.day,t.sidereal_deg);app=linregress(t.day,t.central_deg)
   pred=linregress(t.day[:-1],t.sidereal_deg[:-1]);L=pred.intercept+pred.slope*t.day.iloc[-1]-t.observer_deg.iloc[-1]
   px,py=project(f,L,t.latitude[:-1].mean());miss=np.hypot(px-t.x.iloc[-1],py-t.y.iloc[-1])
   v=fit.slope*np.pi/180*R_sun.to_value(u.km)*np.cos(np.radians(t.latitude.mean()))/86400
   trials=[linregress(t.day.drop(i),t.sidereal_deg.drop(i)).slope for i in t.index]
   result=dict(track=name,cut=cut,dr=dr,n=len(t),latitude=t.latitude.mean(),rate=fit.slope,synodic=app.slope,period=360/fit.slope,apparent=360/app.slope,speed_kms=v,px=px,py=py,miss=miss,scatter_deg=np.std(t.sidereal_deg-fit.intercept-fit.slope*t.day),omit_min=min(trials),omit_max=max(trials))
   tests.append(result)
   if cut==.62 and dr==0:
    assert len(t)==len(seeds)
    tracks+=t.to_dict('records')
for k,q in [('solar_frames',[dict(stamp=k,**v) for k,v in frames.items()]),('spot_centers',allspots),('spot_tracks',tracks),('spot_rates',tests)]:pd.DataFrame(q).to_csv('records/'+k+'.csv',index=False)
q=pd.DataFrame(tests);print(q.query('dr==0 and cut==.62').round(3).to_string(index=False));print(q.groupby('track').rate.agg(['min','max','count']));print(pd.DataFrame(tracks).tail(1).to_string(index=False))
assert len({r['track'] for r in tracks})==len(groups)
(P/'sunspots').write_text(json.dumps(dict(frames=frames,tracks=tracks,tests=tests),separators=(',',':')))
