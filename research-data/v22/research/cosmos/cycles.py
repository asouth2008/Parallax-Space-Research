import pandas as pd,numpy as np,json
from scipy.optimize import minimize_scalar
from pathlib import Path
def basis(x,p,n):
 u=2*np.pi*x[:,None]*np.arange(1,n+1)/p
 return np.column_stack([np.ones(len(x)),np.cos(u),np.sin(u)])
def rms(r):return np.sqrt(np.mean(r*r))
b='../photometry/record/'
paths=[b+'comparison',b+'holdout','records/extra','records/october','records/extension']
d=pd.concat([pd.read_csv(f+'.csv').assign(src=i) for i,f in enumerate(paths)],ignore_index=True).sort_values('hours')
per=pd.read_csv(b+'periods.csv')
records=[];pred=[];assets={}
for id in (20186,11969,13603):
 z=d[d.target==id].copy();x=z.hours.values;old=z.src.values==0;train=old&(x>=0);extra=z.src.values==4
 k=['psf_rel','ap02_rel','ap04_rel'];y=np.median(z[k].values/z[old&z.hours.between(9,13)][k].median().values,1);y/=np.median(y[train])
 print(id,len(x),sum(extra),np.ptp(x)/24,z.utc.min(),z.utc.max())
 assert np.isfinite(y).all()
 def fit(p,mask):
  A=basis(x,p,n);c=np.linalg.lstsq(A[mask],y[mask],rcond=None)[0];return A@c,c
 tests=[]
 for mult in (1,2):
  n=3*mult
  row=per.query('target==@id and series=="rel" and multiple==@mult').iloc[0]
  center=row.alias1_hr
  def run(p,mask,stage,test):
   pr,c=fit(p,mask);r=rms((pr-y)[test]);cc=np.corrcoef(pr[test],y[test])[0,1];flat=rms(y[test]-np.mean(y[test]));records.append([id,stage,p,n,sum(mask),sum(test),r,flat,cc])
   if stage in ('prior','all','through_november'):
    print(stage,round(p,7),round(r,5),round(flat,4),round(cc,3))
    tests.append(dict(stage=stage,p=p,n=n,r=r,flat=flat,cc=cc,curve=(basis(np.linspace(0,1,201),1,n)@c).round(5).tolist()))
    for j in np.where(test)[0]:pred.append([id,stage,p,z.file.iloc[j],z.utc.iloc[j],x[j],x[j]/p%1,y[j],pr[j],y[j]-pr[j]])
  run(center,train,'prior',extra)
  run(row.train_period_hr,train,'training',extra)
  for stage,mask in [('through_november',z.utc.values<'2026-12'),('all',np.ones(len(y),bool))]:
   def loss(p):return rms((fit(p,mask)[0]-y)[mask])
   grid=np.linspace(.97*center,1.03*center,1801);scores=np.array(list(map(loss,grid)))
   inds=1+np.where((scores[1:-1]<scores[2:])&(scores[1:-1]<scores[:-2]))[0]
   for rank,j in enumerate(inds[np.argsort(scores[inds])[:4]]):
    p=minimize_scalar(loss,method='bounded',bounds=(grid[j-1],grid[j+1]),options={'xatol':1e-10}).x
    run(p,mask,stage if rank==0 else stage+'_alias'+str(rank),~mask if stage!='all' else mask)
 assets[str(id)]=dict(tests=tests,rows=[[round(h,8),round(a,5),int(s),u] for h,a,s,u in zip(x,y,z.src,z.utc)])
Path('assets/history').write_text(json.dumps(assets,separators=(',',':')))
pd.DataFrame(records,columns='target stage period_hr harmonics fit_n score_n rms best_constant_rms correlation'.split()).to_csv('records/period_checks.csv',index=False)
pd.DataFrame(pred,columns='target stage period_hr file utc hours phase measured expected residual'.split()).to_csv('records/period_samples.csv',index=False)
