import numpy as np,pandas as pd,json,io
from pathlib import Path
from jpl import moons
tab=pd.read_csv('records/satellites.csv');src=tab[tab.primary_epoch].set_index('code')
cl='jd_tdb stamp x y z vx vy vz'.split()
allrows=[];sumrows=[];tracks={};longs={}
for m in moons:
 txt=Path('motion/jpl%d.vec'%m).read_text()
 assert ('('+str(m)+')') in txt and ('('+str(m//100)+'99)') in txt
 d=pd.read_csv(io.StringIO(txt.split('$$SOE')[1].split('$$EOE')[0]),header=None,usecols=range(8),names=cl)
 assert len(d)==721
 d['code']=m;allrows.append(d)
 q=src.loc[m]
 xyz=d[['x','y','z']].values;v=d[['vx','vy','vz']].values;dist=np.linalg.norm(xyz,axis=1)
 normal=np.cross(xyz,v).mean(0);normal/=np.linalg.norm(normal)
 e1=xyz[0]/dist[0];e2=np.cross(normal,e1);e2/=np.linalg.norm(e2)
 angle=np.unwrap(np.arctan2(xyz@e2,xyz@e1));tm=d.jd_tdb.values-d.jd_tdb.iloc[0]
 # Shortest period (Phobos) needs more than two samples per orbit. Select the winding count using the sign of r cross v.
 angle=np.r_[0,np.cumsum(np.diff(angle)%(2*np.pi))]
 rate=np.polyfit(tm,angle,1)[0];period=2*np.pi/rate
 longs[m]=np.unwrap(np.arctan2(d.y,d.x))
 tracks[str(m)]=np.c_[xyz.round(1),v.round(6)].tolist()
 sumrows.append([m,q.moon,q.days,period,period-q.days,dist.min(),dist.max(),np.linalg.norm(v,axis=1).mean(),4*np.pi**2*q.a_km**3/(period*86400)**2])
e=pd.DataFrame(sumrows,columns='code moon mean_table_d arc_period_d difference_d min_km max_km speed_km_s inferred_gm'.split())
print(e.round(5).to_string(index=False))
pd.concat(allrows).to_csv('records/jpl_vectors.csv',index=False)
e.to_csv('records/jpl_summary.csv',index=False)
r=(longs[501]-3*longs[502]+2*longs[503])*180/np.pi%360
print(r.min(),r.max())
pd.DataFrame(dict(jd_tdb=d.jd_tdb,laplace_deg=r)).to_csv('records/laplace.csv',index=False)
Path('assets/statevec').write_text(json.dumps(dict(tracks=tracks,stats=e.to_dict('records'),lap=r.round(5).tolist()),separators=(',',':')))
