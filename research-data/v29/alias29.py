"""Alternative estimators, cadence and width checks. Use full product catalogues for extraction."""
from clock29 import *
from scipy.optimize import minimize_scalar
def get():
 import pyarrow.parquet as pq
 rows=[]
 for j in c+e:
  p=raw/(j['id']+'_cat.parquet')
  assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==j['sha256']
  cols=['ra','dec','psf_flux','psf_flux_err','aper02_flux','aper04_flux','image_flags','x_psf','y_psf','nn_distance']
  m=pq.read_table(p,columns=cols).to_pydict()
  dr=3600*np.hypot((np.array(m['ra'])-136.35380362)*.341,np.array(m['dec'])+70.06509319)
  i=np.argmin(dr);assert dr[i]<.09
  rows.append(dict(id=j['id'],**{k:m[k][i] for k in cols}))
 tab('estimates.csv',rows)
def check(db):
 if '--extract' in sys.argv:get()
 rows=read('estimates.csv')
 U=np.r_[t,u];Y=np.r_[F[:,0]-np.mean(F[:,0]),H[:,0]-np.mean(H[:,0])]
 assert len(rows)==len(U)==190 and np.all(np.isfinite(Y))
 def fit(w,f,y,order=1):
  a=2*np.pi*w*f
  X=np.array([np.ones(len(w))]+[func(a*k) for k in range(1,order+1) for func in [np.sin,np.cos]]).T
  b=np.linalg.lstsq(X,y,rcond=None)[0]
  return b,np.std(y-X@b)
 def refine(w,y):
  f=search(w,y)[0];return minimize_scalar(lambda h:fit(w,1/h,y)[1],bounds=(1/f-.25,1/f+.25),method='bounded').x
 P=refine(U,Y)
 a,b=fit(U,1/P,Y);double=fit(U,.5/P,Y,2)
 print('alias',P,b,double)
 pred=np.sin(2*np.pi*U/P)*a[1]+np.cos(2*np.pi*U/P)*a[2]
 predmin=P*(np.arctan2(a[1],a[2])/(2*np.pi)+.5)
 dates=predmin+np.arange(24,33)*P;dates=dates[dates>=2880][:2]
 print('forecast',dates-2880)
 tests=[]
 for key in ['psf_flux','aper02_flux','aper04_flux','x_psf','y_psf']:
  y=np.array([float(q[key]) for q in rows])
  for sl in [slice(None,len(t)),slice(len(t),None)]:y[sl]=y[sl]/np.mean(y[sl])-1
  z,rms=fit(U,1/P,y)
  tests.append([key,refine(U,y),np.hypot(*z[1:]),np.corrcoef(y,pred)[0,1],rms])
 print(tests)
 # Give each complete comparison its own best frequency in each night's window.
 trials=[]
 for day,T,V in [(18,t,F),(19,u,H)]:
  X=wave(T,freq);inv=np.linalg.pinv(X);val=V[:,np.all(np.isfinite(V),0)];val=val-val.mean(0)
  res=[]
  for split in np.array_split(val,24,axis=1):
   S=X.transpose(0,2,1)@split
   ss=(S*(inv@split)).sum(axis=1)/np.sum(split**2,axis=0)
   res.extend(ss.max(axis=0))
  trials.append([day,len(res)-1,res[0],max(res[1:]),sum(np.array(res[1:])>=res[0])])
 print(trials)
 old=[]
 for filt,det in [('F158','WFI05'),('F184','WFI05'),('F184','WFI08')]:
  rec=db.execute("select start,rel from pulse_curves25 where detector=? and band=? and ok=1 order by start",(det,filt)).fetchall()
  tt=(Time([r[0] for r in rec])-Time('2026-12-18T00:00:00')).sec/60
  y=np.array([r[1] for r in rec]);p=np.sin(2*np.pi*tt/P)*a[1]+np.cos(2*np.pi*tt/P)*a[2]
  old.append([det,filt,len(y),np.corrcoef(p,y)[0,1],np.std(y-p)/np.std(y)])
 print('phase transfer',old)
 dump('alias.json',dict(period=P,minUT=dates.tolist(),tests=tests,rms=b,twice=double[1],fundamental=np.hypot(*double[0][1:3]),trials=trials,old=old))
if __name__=='__main__':check(sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True))
