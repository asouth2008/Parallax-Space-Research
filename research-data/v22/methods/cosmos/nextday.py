from sunmotion import *
def prediction(f,lon,lat,stamp):
 e=get_body_barycentric('earth',stamp)-get_body_barycentric('sun',stamp)
 v=e.xyz.to_value(u.km);dist=np.linalg.norm(v);v/=dist
 b=np.arcsin(v@axis);s=v-(v@axis)*axis;s/=np.linalg.norm(s);e0=direction(f)
 offset=np.degrees(np.arctan2(axis@np.cross(e0,s),e0@s))
 q=dict(f,b0=np.degrees(b),observer_km=dist,radius=f['radius']*f['observer_km']/dist)
 return project(q,lon-offset,lat),q
pred=[]
for label in ['Dec A','Dec B']:
 m=pd.DataFrame(tracks);m=m[m.track==label];f=frames['20261211']
 dt=Time(f['observed'])+1*u.day
 fit=linregress(m['day'],m.sidereal_deg)
 s=fit.intercept+fit.slope*(m.day.iloc[-1]+1)-m.observer_deg.iloc[-1]
 (x,y),q=prediction(f,s,m.latitude.mean(),dt)
 pred.append(dict(track=label,stamp=dt.isot,longitude_model=s,mean_lat=m.latitude.mean(),cx=q['cx'],cy=q['cy'],radius=q['radius'],x=x,y=y,fx=(x-q['cx'])/q['radius'],fy=(y-q['cy'])/q['radius']))
print(pred)
pd.DataFrame(pred).to_csv('records/solar_prediction.csv',index=False)
(P/'forecast').write_text(json.dumps(pred))
