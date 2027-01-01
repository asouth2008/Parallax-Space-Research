"""Two visits to Abell 370. Co-register on compact peaks. Stress-test bright structure and the arc."""
from fields31 import *
from scipy.ndimage import shift
from rays33 import cosmo
RA,DEC=39.97535416666667,-1.57826666666665
def run():
 Y,X=np.mgrid[-900:901,-900:901]*.04
 # Predetermined from the full-field image. Sky angles in west/south arcseconds.
 strip=(X>3)&(X<27)&(abs(Y-24.6+.027*(X-16)**2)<1.3)
 rows=[];ds={};visits=[];outcomes=[]
 for b in ['200','115']:
  z,w=sw('jw07345*f'+b,n=900,step=.04)
  a,k=sw('jw09371*f'+b,n=900,step=.04)
  p=stars(z,.04);q=stars(a,.04)
  r=reg(p,q);print(b,r,flush=True)
  assert r['n']>20
  dy,dx=r['dy']/.04,r['dx']/.04
  a=shift(a,(-dy,-dx),order=1,cval=np.nan)
  both=np.isfinite(a+z);r.update(band=b,overlap=both.mean(),arc=both[strip].mean(),arcW1=np.nanmedian(w[strip]),arcW0=np.nanmedian(k[strip]))
  visits.append(r)
  c=np.where(both,z,np.nan);d=np.where(both,a,np.nan)
  def hp(t,s):return smooth(t,s/.0942,.999)-smooth(t,.48/.0942,.998)
  for s in [.15,.24]:
   one,two=hp(d,s),hp(c,s)
   # Use peaks outside arc to normalize throughput, local subtraction suppresses gradients
   peak=(one==maximum_filter(one,11))&(one>.4)&(one<12)&(two>.1)&~strip&np.isfinite(one+two)
   scale=np.nanmedian(two[peak]/one[peak])
   diff=two-scale*one
   blank=diff[(abs(one)<.05)&(abs(two)<.05)&~strip]
   val=mad(blank);ok=strip&np.isfinite(diff)
   strength=(one+two)*.5
   # score matched to local structure via empirical distribution in deciles of mean brightness & local gradient
   grad=np.hypot(*np.gradient(strength))
   def bins(t):return np.searchsorted(np.percentile(t[ok],[25,50,75,95]),t)
   labels=5*bins(grad)+bins(strength)
   norm=np.zeros_like(diff)+np.nan
   for j in range(25):
    mat=(labels==j)&np.isfinite(diff);ref=diff[mat&~strip]
    if len(ref)>300:norm[mat]=(diff[mat]-np.median(ref))/max(mad(ref),val)
   # positions limited to the Dragon arc box. Non-overlapping selected peaks at least ~0.6 arcsec apart
   local=np.where(ok&np.isfinite(norm),abs(norm),0)
   cand=np.argwhere((maximum_filter(local,31)==local)&(local>0))
   cand=sorted(cand,key=lambda yx:-local[tuple(yx)])[:12]
   result=dict(band=b,s=s,scale=scale,nscale=int(peak.sum()),spread=mad(two[peak]/one[peak]),blank=val,arc=mad(diff[ok]),p99=np.nanpercentile(abs(norm[ok]),99.9))
   print(result,flush=True);outcomes.append(result)
   ds[b,s]=diff,norm,cand
  sl=np.s_[900+11*25:900+37*25+1,900+2*25:900+28*25+1]
  if b=='200':
   for i,t in enumerate([d,c]):
    save([t[sl]]*3,'wing'+str(i),405,83)
   full=[sw('jw07345*f'+f,n=600,step=.072)[0] for f in ['356','200','115']]
   save(full,'cluster',510,86)
   save([t[sl]for t in [sw('jw07345*f356',n=900,step=.04)[0],z,sw('jw07345*f115',n=900,step=.04)[0]]],'wing',445,84)
   diff,norm,_=ds[b,.15]
   save([np.clip(v[sl],-5,5)for v in (norm,-abs(norm),-norm)],'change',380,77)
 for i,(y,x)in enumerate(ds['200',.15][2]):
  row=dict(rank=i+1,x=X[y,x],y=Y[y,x],ra=RA-X[y,x]/3600/np.cos(np.deg2rad(DEC)),dec=DEC-Y[y,x]/3600)
  for (b,s),(t,u,_)in ds.items():
   key=b+'_'+str(int(100*s))
   row['diff'+key]=t[y,x];row['score'+key]=u[y,x]
  rows.append(row)
 grid({'cal'+b:np.clip(ds[b,.15][1][sl],-6,6) for b in ['200','115']},'dragon.jpg',440,2)
 table('peaks.csv',rows);print(rows[:2])
 def mid(g):
  d=json.load(open(next(R.glob('jw0'+g+'*f200w.meta'))));return (Time(d['start']).mjd+Time(d['end']).mjd)/2
 dump('dragon.json',dict(visits=visits,results=outcomes,rows=rows,dt=mid('7345')-mid('9371'),pc=cosmo.angular_diameter_distance(.725).value*1e6/206264.806))
if __name__=='__main__':run()
