from periods import *
import math
periods=pd.read_csv('record/periods.csv')
q=pd.read_csv('../cosmos/records/extra.csv')
o=[]
for i in (20186,11969,13603):
 z=get(i); a=q[q.target==i].copy()
 k=['psf_rel','ap02_rel','ap04_rel']
 a['rel']=np.median(a[k].values/np.median(z[z.hours.between(9,13)][k].values,0),1)
 for method in ['rel','psf_rel','ap02_rel','ap04_rel']:
  y=z[method].values;tr=z.hours.values>=0;norm=np.median(y[tr]);y=y/norm
  u=a[method].values/norm
  for mult in (1,2):
   p=periods.query('target==@i and series==@method and multiple==@mult').iloc[0].train_period_hr
   pr,c=fit(z.hours.values,y,p,3*mult,tr)
   pred=basis(a.hours.values,p,3*mult)@c
   if method=='rel':print(i,mult,len(a),np.corrcoef(pred,u)[0,1],rms(pred-u),rms(u-np.median(u)),np.round((u-pred)[:4],3))
   for w,row in enumerate(a.itertuples()):o.append([i,method,mult,p,row.utc,row.hours,row.controls,pred[w],u[w],u[w]-pred[w]])
pd.DataFrame(o,columns='target method multiple p_hr utc hours controls prediction observed residual'.split()).to_csv('../cosmos/records/predict.csv',index=False)
