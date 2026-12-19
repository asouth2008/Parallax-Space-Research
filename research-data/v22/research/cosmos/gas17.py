from profiles17 import *
from scipy.signal import find_peaks
def analyze(a,rom):
 test=[];base=[]
 keys=list(rom)
 for angle,c in [(155.79,1),(155.79,.9),(155.79,1.1),(150.79,1),(160.79,1)]:
  d,q,t=traces(layers(a,c)+([rom[k] for k in keys] if c==1 and angle==155.79 else []),angle)
  labels=['pa','br','aromatic','h212','h470']+keys
  for i,z in enumerate(d):
   if c==1 and angle==155.79:base.append(pd.DataFrame(dict(strip=z,s=q.round(1),**dict(zip(labels,t[:,i])))))
   for k,r in zip(labels,t[:,i]):
    j=np.argmax(r);ii=find_peaks(r,prominence=.08*np.ptp(r),distance=8)[0];ii=sorted(ii,key=lambda p:-r[p])
    s=q[j];x=-s*np.sin(np.radians(angle))-z*np.cos(np.radians(angle));y=-s*np.cos(np.radians(angle))+z*np.sin(np.radians(angle))
    u,v=world(x,y,(ra,dec))
    test.append(dict(strip=z,angle=angle,scale=c,band=k,peak=round(s,1),value=r[j],edge=min(j,len(q)-1-j)<5,secondary=next((round(q[l],1) for l in ii if l!=j),None),ra=u,dec=v))
 return pd.concat(base,ignore_index=True),pd.DataFrame(test)
def summarize(u):
 p=u[(u.angle==155.79)&(u.scale==1)].pivot(index='strip',columns='band',values='peak')
 p['reliable']=(p.pa>-23)&(p.br>-23)
 for k in ['br','aromatic','h212','h470','f158_2','f158_3','f213_2','f213_3']:p['gap_'+k]=(p[k]-p.pa).round(1)
 p['split']=(p.h470-p.h212).round(1)
 p['stable']=u[u.band.isin(['h212','h470'])&(u.angle==155.79)].groupby(['strip','band']).peak.agg(np.ptp).groupby(level=0).max().round(1)
 return p.reset_index()
def build():
 a=images();rom=np.load(V/'wfi.npz')
 rows=[json.loads((V/(k+'.json')).read_text()) for k in filters]+json.loads((V/'wfi.json').read_text())
 t,u=analyze(a,rom);p=summarize(u)
 print(p[['strip','pa','gap_br','gap_aromatic','gap_h212','gap_h470','split','stable','gap_f158_2','gap_f158_3']].to_string(index=False))
 print(p[p.reliable].median())
 for k,d in [('bar_inputs',pd.DataFrame(rows)),('bar_profiles',t),('bar_peaks',u),('bar_summary',p)]:save(k,d)
 l=layers(a);red=np.nanmean([rom['f213_2'],rom['f213_3']],axis=0);blue=np.nanmean([rom['f158_2'],rom['f158_3']],axis=0)
 def col(*v):return jpg(np.dstack([picture(x) for x in v]))
 pack('bar17',dict(views=[col(l[0],l[2],l[4]),col(blue,(blue+red)/2,red),jpg(picture(l[3])),jpg(picture(l[4])),col(a[0],a[4],a[6])],peaks=compact(p,1),profiles=[v.iloc[:,2:].round(2).values.T.tolist() for _,v in t.groupby('strip')],keys=t.columns[2:].tolist()))
if __name__=='__main__':build()
