from skynodes import *
from passes16 import conv
from fetch16 import V
def compute():
 a=pd.read_csv(R/'near_motion.csv',dtype={'source_id':str})
 g=pd.read_csv(V/'gaia.csv',dtype={'source_id':str}).merge(a[['id','source_id']],on='source_id').set_index('id')
 rd=np.random.default_rng(114426)
 names=['ra','dec','parallax','pmra','pmdec']
 def samples(i):
  x=g.loc[i];corr=np.eye(5)
  for j,u in enumerate(names):
   for k,w in enumerate(names[j+1:],start=j+1):corr[j,k]=corr[k,j]=x[u+'_'+w+'_corr']
  err=x[[q+'_error' for q in names]].values.astype(float)
  v=rd.multivariate_normal(np.zeros(5),corr*np.outer(err,err),size=20000)
  v[0]=0
  r=np.deg2rad(x.ra+v[:,0]/3.6e6/np.cos(np.deg2rad(x.dec)));d=np.deg2rad(x.dec+v[:,1]/3.6e6)
  dist=1000/(x.parallax+v[:,2])
  radial=rd.normal(x.radial_velocity,x.radial_velocity_error,len(v));radial[0]=x.radial_velocity
  e=np.c_[np.cos(r)*np.cos(d),np.sin(r)*np.cos(d),np.sin(d)]
  east=np.c_[-np.sin(r),np.cos(r),r*0]
  north=np.cross(e,east)
  vel=e*radial[:,None]+4.74047046e-3*dist[:,None]*(east*(x.pmra+v[:,3])[:,None]+north*(x.pmdec+v[:,4])[:,None])
  return e*dist[:,None],vel,e
 data={i:samples(i) for i in sorted(g.index)}
 rows=[]
 for i,j in [(4544,4259),(4207,4206),(5437,5300),(5537,5506),(5537,5503),(5449,919)]:
  p,v,e=data[i];q,w,f=data[j];a,b=p-q,v-w
  def run(b):
   y=-(a*b).sum(1)/(b*b).sum(1)
   return y/conv,np.linalg.norm(a+y[:,None]*b,axis=1)*206264.806
  y,d=run(b)
  r=dict(a=i,b=j,years=y[0],au=d[0],rv_p_a=g.loc[i].rv_chisq_pvalue,rv_p_b=g.loc[j].rv_chisq_pvalue)
  for k,z in [('au',d),('yr',y)]:
   for l in [5,16,50,84,95]:r[k+str(l)]=np.percentile(z[1:],l)
  for s in [-1,1]:r['plus1' if s>0 else 'minus1']=run(b-s*f)[1][0]
  if j==4259:r['rv_alt']=run(b-(-33.986099-g.loc[j].radial_velocity)*f)[1][0]
  rows.append(r)
 return pd.DataFrame(rows)
if __name__=='__main__':
 a=compute();print(a.round(4).to_string(index=False));save('flyby_errors',a)
