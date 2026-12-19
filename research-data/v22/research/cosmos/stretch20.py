from skynodes import *
import pickletools
from scipy.optimize import curve_fit
V=Path('vault20')
def extract():
 rows=[];hashes={}
 for b in 'griz':
  f=V/(b+'BAND_pickled_data');raw=f.read_bytes();hashes[f.name]=hashlib.sha256(raw).hexdigest()
  a,w=[v for op,v,_ in pickletools.genops(raw) if op.name=='BINBYTES']
  c=np.frombuffer(a,'<i8');x=np.frombuffer(w,'<f8').reshape(5,-1)
  assert len(c)==x.shape[1] and len(c)==len(set(c))
  rows.append(pd.DataFrame(dict(cid=c,band=b,z=x[0],width=x[1],err=x[2],floor=x[3],err_data=x[4])))
 d=pd.concat(rows)
 p=V/'head20.fits.gz';hashes[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
 a=fits.getdata(p,1);t=pd.DataFrame(dict(cid=np.asarray(a.SNID).astype(int),ra=a.RA.astype(float),dec=a.DEC.astype(float),zhel=a.REDSHIFT_HELIO.astype(float),nobs=a.NOBS.astype(int)))
 t=t[t.cid.isin(d.cid)];assert t.cid.is_unique
 t.to_csv(V/'despos.csv',index=False);d.to_csv(V/'deswidth.csv',index=False)
 (V/'des.sha').write_text(json.dumps(hashes))
def solve_des():
 t=pd.read_csv(V/'deswidth.csv');t=t[(t.err>0)&(t.width>t.err)].copy();t['sq']=t.err**2
 d=t.groupby('cid').agg(z=('z','mean'),width=('width','mean'),bands=('width','size'),var=('sq','sum')).reset_index()
 d['error']=np.sqrt(d['var'])/d.bands
 d=d.merge(pd.read_csv(V/'despos.csv'),on='cid',how='left')
 print(len(t),len(d),d.ra.count(),d.z.min(),d.z.max(),d.width.max(),d.width.min(),(d.z-d.zhel).abs().median())
 c=SkyCoord(d.ra,d.dec,unit='deg').galactic;d['l']=c.l.deg;d['b']=c.b.deg
 d['mpc']=cos.comoving_distance(d.z.values).value;d['gyr']=cos.lookback_time(d.z.values).value
 d['rest30']=30/(1+d.z);d['residual']=d.width-1-d.z
 fits20=[]
 def fit(q,k):
  z=q.z.values;err=q.error.values;w=q.width.values
  a,c=curve_fit(lambda x,n:(1+x)**n,z,w,sigma=err,absolute_sigma=True)
  fits20.append([k,len(q),a[0],np.sqrt(c[0,0]),np.sum(((w-(1+z)**a[0])/err)**2)/(len(q)-1)])
 fit(d,'all');fit(d[d.bands>=3],'3plus')
 for k in 'griz':fit(t[t.band==k].rename(columns={'err':'error'}),k)
 f=pd.DataFrame(fits20,columns='selection n exponent formal_err chi_reduced'.split())
 print(f);print(d.loc[d.z.idxmax()])
 save('des_duration',d);save('des_models',f)
 pack('stretch20',dict(events=compact(d[['cid','ra','dec','z','width','error','bands','l','b','mpc','gyr']],6),fits=compact(f,6)))
if __name__=='__main__':
 if not (V/'despos.csv').exists():extract()
 solve_des()
