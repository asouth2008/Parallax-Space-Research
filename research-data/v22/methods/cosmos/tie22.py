"""Register the public JWST Galactic Center survey to the Parallax reference grid."""
from skynodes import *
from uf22 import urls
D=Path('vault22')
def xy(t):
 return np.column_stack([(t.ra.values-266.535)*3600*np.cos(np.radians(-28.705)),(t.dec.values+28.705)*3600])
def extract():
 out=[];files=[]
 for n,u in urls().items():
  p=Path('uf22')/n;f=int(n[:3]);data=fits.getdata(p,1)
  a=pd.DataFrame({k:np.array(data[v],dtype=float) for k,v in zip('ra dec flux flux_err nmatch_good qfit saturated clean'.split(),['skycoord.ra','skycoord.dec','flux','flux_err','nmatch_good','qfit','is_saturated','sky_clean'])})
  t=a[np.max(abs(xy(a)),axis=1)<11.3].copy();t['band']=f;t['row0']=t.index
  out.append(t);files.append([f,u,hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),len(a),len(t)])
 pd.concat(out).to_csv(D/'uf.csv',index=False)
 pd.DataFrame(files,columns='band url sha256 n_total n_local'.split()).to_csv(D/'uf_sources.csv',index=False)
def tie():
 s=pd.read_csv(R/'brick_stars.csv');p=xy(s);r=cKDTree(p);a=pd.read_csv(D/'uf.csv');near=[];stats=[];out=[]
 for b,t in a.groupby('band'):
  q=xy(t);tree=cKDTree(q);u=np.zeros(2)
  for lim in [.14,.095,.075,.064]:
   d,j=tree.query(p+u);k=r.query(q-u)[1];good=(k[j]==np.arange(len(s)))&(d<lim)
   u=np.median(q[j[good]]-p[good],axis=0)
  d,j=tree.query(p+u);k=r.query(q-u)[1];good=(k[j]==np.arange(len(s)))&(d<.08)
  stats.append([b,*u,good.sum(),np.median(d[good]),np.quantile(d[good],.9)])
  for i in range(len(s)):
   if not good[i]:continue
   v=t.iloc[j[i]];out.append([int(s.id.iloc[i]),b,int(v.row0),v.ra,v.dec,d[i],v.flux,v.flux_err,int(v.nmatch_good),v.qfit,int(v.saturated),int(v.clean)])
   if s.id.iloc[i] in [22,24,68,38]:
    for h in tree.query_ball_point(q[j[i]],.48):
     w=t.iloc[h];x,y=q[h]-q[j[i]];near.append([int(s.id.iloc[i]),b,int(w.row0),x,y,np.hypot(x,y),w.flux/v.flux])
 m=pd.DataFrame(out,columns='id band row0 ra dec residual flux flux_err nmatch_good qfit saturated clean'.split())
 a=pd.DataFrame(near,columns='id band row0 east north gap ratio'.split()).sort_values(['id','band','gap'])
 f=pd.read_csv(D/'uf_sources.csv').merge(pd.DataFrame(stats,columns='band east north pairs median p90'.split()))
 save('brick_survey',m);save('brick_ties',f);save('brick_survey_neighbors',a)
 print(f[['band','pairs','median','p90']]);print(m[m.id.isin([22,24,38,68])].groupby('id').size());print(a[a.band==212].round(4))
 L=json.loads(Path('assets/check22').read_text());L.update(survey=compact(m[m.id.isin([22,24,68,38])],8),neighbors=compact(a),ties=compact(f.drop(columns=['url','sha256'])));pack('check22',L)
if __name__=='__main__':extract();tie()
