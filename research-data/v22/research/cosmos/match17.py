from getplanet17 import *
from skynodes import *
def collect():
 out=[]
 a=pd.read_csv('records/planets.csv')
 for n in ids:
  s=a[a.hostname=='Kepler-'+str(n)].iloc[0]
  for k in cats(n)+(more() if n==66 else []):
   if not (V/k).exists():continue
   d=pd.read_parquet(V/k)
   d['sep']=np.hypot((d.ra-s.ra)*np.cos(np.radians(s.dec)),d.dec-s.dec)*3600
   p=d.sort_values('sep').iloc[0]
   out.append(dict(host=s.hostname,file=k,band=k.split('_')[-2],sep=p.sep,ra=p.ra,dec=p.dec,flag=p.psf_flags,warn=p.warning_flags,image=p.image_flags,flux=p.psf_flux,err=p.psf_flux_err,second=d.sep.nsmallest(2).iloc[-1],url=base+k,digest=hashlib.sha256((V/k).read_bytes()).hexdigest()))
 return pd.DataFrame(out)
if __name__=='__main__':print(collect().drop(columns=['file','url','digest','ra','dec']).round(3).to_string(index=False))
