from grid import *
from scipy.optimize import minimize_scalar
def basis(x,p,terms):
 u=2*np.pi*x[:,None]*np.arange(1,terms+1)/p
 return np.column_stack([np.ones(len(x)),np.cos(u),np.sin(u)])
def fit(x,y,p,n,mask):
 b=basis(x,p,n)
 c=np.linalg.lstsq(b[mask],y[mask],rcond=None)[0]
 return b@c,c
def rms(a):return np.sqrt(np.mean(a**2))
def do(i,p0,method='rel'):
 z=get(i)
 x=z.hours.values;y=z[method].values.astype(float)
 tr=x>=0;val=(x<0)
 y=y/np.median(y[tr])
 for double in [1,2]:
  n=double*3
  def loss(p,both=False):
   res=y-fit(x,y,p,n,tr)[0]
   return rms(np.r_[res[tr],res[val]-np.median(res[val])]) if both else rms(res[tr])
  p=minimize_scalar(loss,bounds=(double*p0*.91,double*p0*1.09),method='bounded').x
  pred,c=fit(x,y,p,n,tr);res=y-pred;err=res[val]-np.median(res[val])
  fine=np.linspace(0,p,1000,endpoint=False);u=basis(fine,p,n)@c
  ps=np.linspace(p*.945,p*1.055,901)
  vs=np.array([loss(pp,True) for pp in ps]);ix=1+np.where((vs[1:-1]<vs[:-2])&(vs[1:-1]<vs[2:]))[0]
  al=ix[np.argsort(vs[ix])[:4]]
  if method=='rel':
   print(i,double,round(p,5),'train',round(loss(p),4),'prior',round(rms(err),4),'corr',round(np.corrcoef(pred[val],y[val])[0,1],3),'min1+2',np.round([u.min(),u[(np.argmin(u)+500)%1000],u.max()],4), 'joint',np.round(ps[al],5),vs[al].round(4))
  yield [i,method,double,n,p,loss(p),rms(err),rms(y[val]-np.median(y[val])),np.corrcoef(pred[val],y[val])[0,1],u.min(),u[(np.argmin(u)+500)%1000],u.max(),fine[u.argmin()],*sum(([ps[a],vs[a]] for a in al[:3]),[])]
if __name__=='__main__':
 rows=[]
 for i,p0 in [(20186,6.36),(11969,5.48),(13603,9.5)]:
  for k in ['rel','ap02_rel','ap04_rel','psf_rel']:
   rows+=list(do(i,p0,k))
 pd.DataFrame(rows,columns='target series multiple harmonics train_period_hr train_rms nov17_rms nov17_flat_rms nov17_r train_fit_min half_cycle_later train_max min_phase_hr alias1_hr rms1 alias2_hr rms2 alias3_hr rms3'.split()).to_csv('record/periods.csv',index=False)
