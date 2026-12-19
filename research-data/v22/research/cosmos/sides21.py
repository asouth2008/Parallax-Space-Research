"""Sensitivity of the satellite comparison to sky coverage."""
from pathlib import Path
import numpy as np,pandas as pd
p=pd.read_csv('records/perspective.csv')
def summary(q):
 return [len(q)]+[np.sqrt(np.mean(q[k]**2)) for k in ['FullRes','GiantsRes']]
rows=[]
for s in ['east','north','z']:
 for sign in [-1,1]:rows.append([s,sign,*summary(p[p[s]*sign>0])])
for i,r in p.iterrows():rows.append(['omit '+r.key,0,*summary(p.drop(i))])
q=pd.DataFrame(rows,columns=['axis','sign','n','full','giants']);q['difference']=q.full-q.giants
print(q.head(6),q.difference[6:].agg(['min','max']))
f=Path('vault21/sides.csv')
if f.exists():pd.testing.assert_frame_equal(pd.read_csv(f),q)
else:q.to_csv(f,index=False)
rows=[]
for d in range(738,796):
 a=p.copy();z=p.z+761;radial=-301*z/p.d
 for k in ['Full','Giants']:a[k+'Res']=p.vlos_systemic-radial-(p[k]-radial)*d/761
 for j,v in enumerate([a,a[z<d],a[z>=d]]):
  n,f,g=summary(v);rows.append([d,['all','near','far'][j],n,f,g,f-g])
t=pd.DataFrame(rows,columns='kpc sample n full giants delta'.split())
f=Path('vault21/depth.csv')
if f.exists():pd.testing.assert_frame_equal(pd.read_csv(f),t)
else:t.to_csv(f,index=False)
