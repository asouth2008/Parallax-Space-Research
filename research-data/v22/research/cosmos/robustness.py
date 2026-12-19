from pathlib import Path
import pandas as pd,numpy as np, os,sys
from astropy.coordinates import SkyCoord
from astropy.cosmology import Planck18 as cos
from itertools import combinations
g=pd.read_csv('records/components.csv');a=pd.read_csv('records/JADES.csv').set_index('Unique_ID')
rows=[]
for k,t in g.groupby('group'):
 for i,j in combinations(t.Unique_ID,2):
  m=a.loc[i];n=a.loc[j]
  if m.NIRCam_DR5_ID>0 and m.NIRCam_DR5_ID==n.NIRCam_DR5_ID:continue
  arc=SkyCoord(m.RA_TARG,m.Dec_TARG,unit='deg').separation(SkyCoord(n.RA_TARG,n.Dec_TARG,unit='deg')).arcsec
  z=(m.z_Spec+n.z_Spec)*.5
  dv=abs(m.z_Spec-n.z_Spec)*299792.458/(1+z)
  proj=arc*cos.kpc_proper_per_arcmin(z).value/60
  rows.append([k,i,j,arc,proj,dv])
r=pd.DataFrame(rows,columns='group left right arcsec projected_kpc dv_kms'.split())
r.to_csv('records/pair_sensitivity.csv',index=False);print(r.head(5).to_string())
os.chdir('../photometry');sys.path.insert(0,os.getcwd())
from periods import *
pr=pd.read_csv('record/periods.csv')
sp=[];hist=[]
for target in [20186,11969,13603]:
 z=get(target);x=z.hours.values;tr=x>=0
 y=z.rel.values;norm=np.median(y[tr]);y=y/norm
 st=pr[(pr.target==target)&(pr.series=='rel')]
 b=st.iloc[0];l=st.iloc[1]
 for p,n in [(b.train_period_hr,3),(b.alias1_hr,3),(l.train_period_hr,6),(l.alias1_hr,6),(l.alias2_hr,6)]:
  _,c=fit(x,y,p,n,tr)
  for test,f in [('Oct 24','../cosmos/records/october.csv'),('Nov 17','record/holdout.csv'),('Nov 29–30','../cosmos/records/extra.csv')]:
   testdf=pd.read_csv(f);q=testdf[testdf.target==target];k=['psf_rel','ap02_rel','ap04_rel']
   o=np.median(q[k].values/z[z.hours.between(9,13)][k].median().values,1)/norm
   pred=basis(q.hours.values,p,n)@c
   sp.append([target,p,n,test,len(o),rms(pred-o),np.corrcoef(pred,o)[0,1] if len(o)>2 else None])
   for row,meas,expected in zip(q.itertuples(),o,pred):
    hist.append([target,p,n,test,row.utc,row.hours,meas,expected,meas-expected])
r=pd.DataFrame(sp,columns='id period_hr terms visit n rmse corr'.split());print(r[:15].to_string(index=False));r.to_csv('../cosmos/records/cycle_tests.csv',index=False)
pd.DataFrame(hist,columns='id period_hr terms visit utc hours observed prediction residual'.split()).to_csv('../cosmos/records/cycle_detail.csv',index=False)
