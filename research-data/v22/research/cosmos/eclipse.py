# Hold out the same contiguous trough from all three methods at once.
import pandas as pd,numpy as np
from pathlib import Path
t=pd.concat([pd.read_csv(f) for f in ['../photometry/record/comparison.csv','records/extra.csv','../photometry/record/holdout.csv']])
def design(x,p,h):
 y=2*np.pi*x[:,None]*np.arange(1,h+1)/p
 return np.c_[np.ones(len(x)),np.sin(y),np.cos(y)]
out=[];details=[];mins=[]
for target,half,t0 in [(20186,6.61586,-.3),(11969,5.40975,3.62)]:
 s=t[t.target==target].sort_values('hours');x=s.hours.to_numpy()
 z=s[['psf_rel','ap02_rel','ap04_rel']].values
 z=z/np.median(z[x>=0],axis=0);z=np.c_[np.median(z,axis=1),z]
 for m,name in enumerate(['median','profile','small','large']):
  y=z[:,m]
  for i in range(4):
   ctr=t0+i*half
   if name!='median' or i>0 or target==11969:
    for width in [.50,.65,.80]:
     a=(abs(x-ctr)<=width)&(x>=0)
     if a.sum()<4 or min(x[a])>ctr-.1 or max(x[a])<ctr+.1:continue
     aa,bb,cc=np.polyfit(x[a]-ctr,y[a],2)
     if aa>0 and abs(bb/(2*aa))<.35:mins.append([target,name,i,width,a.sum(),ctr-bb/(2*aa),cc-bb*bb/(4*aa)])
   for width in [.8,1.,1.2]:
    te=(abs(x-ctr)<=width)&(x>=0);tr=(x>=0)&~te
    for terms in [2,3,4]:
     for mult in [1,2]:
      X=design(x,half*mult,terms*mult)
      b=np.linalg.lstsq(X[tr],y[tr],rcond=None)[0];r=X[te]@b
      out.append([target,name,i,width,terms,mult,sum(te),np.mean((y[te]-r)**2)**.5,np.mean(abs(y[te]-r))])
      if name=='median' and width==1 and terms==3:
       details.extend([[target,i,mult,x0,y0,r0] for x0,y0,r0 in zip(x[te],y[te],r)])
p=pd.DataFrame(out,columns='target method dip width terms multiple n rms mae'.split())
p.to_csv('records/dip_checks.csv',index=False)
v=pd.DataFrame(mins,columns='target method dip width n center_hr minimum'.split())
v.to_csv('records/minima.csv',index=False)
pd.DataFrame(details,columns='target dip multiple hour flux predicted'.split()).to_csv('records/dip_predictions.csv',index=False)
print(v[(v.method=='median')].round(4).to_string(index=False))
m=p[(p.method=='median')&(p.width==1)&(p.terms==3)]
print(m.round(4).to_string(index=False))
def pool(t):return np.average(t.rms**2,weights=t.n)**.5
w=p.groupby(['target','method','width','terms','multiple']).apply(pool,include_groups=False).unstack()
print(w.loc[20186,'median'].round(4));print(w.loc[11969,'median'].round(4))
print((w[1]>w[2]).groupby(['target','method']).sum())
# Within each fold normalize on training data only. Re-estimate the frequency on a local grid.
def fitgrid(x,z,ctr,p,terms=3):
 te=abs(x-ctr)<=1;tr=~te
 y=np.median(z/np.median(z[tr],axis=0),axis=1)
 out=[]
 for mult in [1,2]:
  opts=[]
  for h in np.linspace(p*.98,p*1.02,161):
   X=design(x,h*mult,terms*mult)
   b=np.linalg.lstsq(X[tr],y[tr],rcond=None)[0];r=X@b-y
   opts.append((np.mean(r[tr]**2)**.5,h*mult,np.mean(r[te]**2)**.5,np.mean(abs(r[te])),int(te.sum())))
  out.append(min(opts))
 return out
results=[]
for target,half,t0 in [(20186,6.61586,-.3),(11969,5.40975,3.62)]:
 s=t[(t.target==target)&(t.hours>=0)].sort_values('hours');x=s.hours.to_numpy()
 z=s[['psf_rel','ap02_rel','ap04_rel']].values
 for j in range(4):
  for terms in [2,3,4]:
   for k,vals in enumerate(fitgrid(x,z,t0+j*half,half,terms)):results.append([target,j,terms,k+1,*vals])
q=pd.DataFrame(results,columns='target dip terms multiple train_rms period_hr rms mae n'.split())
print(q[q.terms==3].round(5).to_string(index=False))
print(q.groupby(['target','terms','multiple']).apply(pool,include_groups=False).unstack().round(5))
q.to_csv('records/dip_refits.csv',index=False)
