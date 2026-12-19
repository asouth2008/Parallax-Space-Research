"""Exploratory time transfer. Fit Dec 18 only, evaluate phase on Dec 19. UTC starts."""
from disk29 import *
from astropy.time import Time
def data(tag):
 m=np.load(out/(tag+'.npz'));c=json.load(open(out/(tag+'.json')))
 t=(Time([a['start'] for a in c])-Time('2026-12-18T00:00:00')).sec/60
 return t,m['flux'].astype(float),c
t,F,c=data('train');u,H,e=data('control29')
freq=np.linspace(1/360,1/20,10001)
def wave(t,f):
 a=t[:,None]*f*2*np.pi
 return np.stack([np.cos(a),np.sin(a),np.ones_like(a)],2).transpose(1,0,2)
def search(t,y):
 m=np.isfinite(y);X=wave(t[m],freq);a=np.linalg.pinv(X)@y[m]
 cost=np.mean((X@a[:,:,None]-y[m][None,:,None])**2,axis=(1,2))
 i=cost.argmin()
 return freq[i],a[i],cost
def run():
 v=F[:,0];y=H[:,0]
 f,a,cost=search(t,v)
 pred=lambda u:(wave(u,np.array([f]))[0]@a)
 v0=pred(u)
 def score(y):
  b=np.isfinite(y); x=v0[b]-v0[b].mean();z=y[b]-y[b].mean()
  return [np.corrcoef(x,z)[0,1],np.mean(x*z)/np.mean(x*x),np.std(z-x)/np.std(z)]
 r=np.array([score(h) for h in H.T])
 tu=np.r_[t,u];yz=np.r_[v-np.nanmean(v),y-np.nanmean(y)]
 g,b,chi=search(tu,yz)
 alt,d,_=search(u,y)
 # Uncertainty conditional on independent residuals (diagnostic only).
 rng=np.random.default_rng(29)
 k=np.isfinite(v);x=wave(t[k],freq[np.abs(freq-f)<.0009]);A=np.linalg.pinv(x)
 w=pred(t[k]);yy=w[:,None]+rng.choice(v[k]-w,(k.sum(),500));p=A@yy
 res=np.sum((x@p-yy)**2,axis=1)
 per=np.percentile(1/freq[np.abs(freq-f)<.0009][res.argmin(0)],[16,84])
 # Compare with v25 independent shorter light curves separately.
 extra=[]
 with sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True) as db:
  for filt,det in [('F158','WFI05'),('F184','WFI05'),('F184','WFI08')]:
   rows=db.execute('select start,rel from pulse_curves25 where band=? and detector=? and ok=1 order by start',(filt,det)).fetchall()
   tt=(Time([i for i,j in rows])-Time(rows[0][0])).sec/60
   Y=np.array([j for i,j in rows]);X=wave(tt,np.array([g]))[0]
   sol=np.linalg.lstsq(X,Y,rcond=None)[0];extra.append([filt,det,len(tt),np.ptp(tt),np.hypot(*sol[:2]),np.std(Y-X@sol)])
 print('extra',extra)
 C=json.load(open(out/'control29_scan.json'));R=dict(P=1/f,P2=1/alt,Pboth=1/g,interval=per.tolist(),semi=np.hypot(*a[:2]),r=r[0,0],scale=r[0,1],loss=r[0,2],maxctrl=r[1:,0].max(),higher=int((r[1:,0]>=r[0,0]).sum()),ctrl95=np.percentile(r[1:,0],95),coeff=a.tolist(),extra=extra)
 print(R)
 tab('phase.csv',[dict(utc=j['start'],day=day,x=j['x'],y=j['y'],flux=val,fit=z,id=j['id']) for day,rows,values,times in [(18,c,v,t),(19,e,y,u)] for j,val,z in zip(rows,values,pred(times))])
 dump('clock.json',dict(R,v=[None if not np.isfinite(i) else i for i in v],t=t.tolist(),u=u.tolist(),y=C['flux'],scan=[C['n'],C['depth'],C['exceed'],C['p95']]))
if __name__=='__main__':run()
