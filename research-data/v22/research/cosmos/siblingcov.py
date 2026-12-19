from flashget import *
import pandas as pd,numpy as np,hashlib
fn='sn.cov';p=Path('flash/'+fn)
if not p.exists():run({fn:pn+'4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES_STAT%2BSYS.cov'})
v=np.fromfile(p,sep=' ');print(len(v),v[0])
a=pd.read_csv('records/pantheon_rows.csv');s=pd.read_csv('records/sibling_tests.csv')
assert v[0]==len(a);C=v[1:].reshape(len(a),len(a))
ids=a[a.event.isin(s.early.tolist()+s.late.tolist())]
print(ids[['event','CID','row_id']])
sub=C[ids.row_id][:,ids.row_id];assert np.allclose(sub,sub.T,atol=1e-6)
pd.DataFrame([(int(i),int(j),C[i,j]) for i in ids.row_id for j in ids.row_id],columns=['row1','row2','cov_mag2']).to_csv('records/sibling_cov.csv',index=False)
for i,r in s.iterrows():
 w=np.zeros(len(a))
 for flag,num in [(-1,r.early),(1,r.late)]:
  mask=a.event==num;assert mask.sum()<=2;w[mask]=flag/mask.sum()
 se=np.sqrt(w@C@w)
 assert abs(w@a.MU_SH0ES-r.delta_mu)<1.e-6
 s.loc[i,['sigma_mag','abs_z']]=[se,abs(r.delta_mu)/se]
print(s[['host','delta_mu','sigma_mag','abs_z']])
s.to_csv('records/sibling_tests.csv',index=False)
Path('assets/sibs').write_text(s.to_json(orient='records',double_precision=7))
Path('flash/sncov.sha256').write_text(hashlib.sha256(p.read_bytes()).hexdigest())
