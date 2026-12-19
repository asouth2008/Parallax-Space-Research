from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree
from periods import *
import glob,pyarrow.parquet as pq,datetime as dt,os,hashlib
s=pd.read_csv('record/shortlist.csv');p=pd.read_csv('record/periods.csv');out=[];prod=[]
lc=np.load('lc.npz')
def xy(r,d):return np.c_[(r-80.4)*1255,(d+69.57)*3600]
pos=xy(lc['ra'][:,0],lc['dec'][:,0]);epoch=dt.datetime.fromisoformat(lc['times'][0])
for f in sorted(glob.glob('../cosmos/data/r01008*parquet')):
 t=pq.read_table(f,columns='label ra dec psf_flags image_flags warning_flags psf_flux psf_flux_err aper02_flux aper04_flux nn_distance'.split())
 tm=t.schema.metadata[b'roman.meta.coadd_info.time_mean'].decode();h=(dt.datetime.fromisoformat(tm)-epoch).total_seconds()/3600
 a={k:t[k].to_numpy() for k in t.column_names};q=xy(a['ra'],a['dec']);tree=cKDTree(q);d,j=tree.query(pos)
 shift=np.median((q[j]-pos)[d<.1],0)
 d,j=tree.query(pos+shift)
 filename=os.path.basename(f);prod.append([filename,len(t),tm,hashlib.sha256(open(f,'rb').read()).hexdigest()])
 for i in s.target:
  k=i-1;l=j[k];out.append([i,filename,filename.split('_')[-2],tm,h,d[k],*shift,*[a[c][l] for c in t.column_names]])
df=pd.DataFrame(out,columns=['target','file','band','utc','hours','d_arcsec','dx','dy']+t.column_names)
df['good']=(df.d_arcsec<.08)&(df.psf_flags==0)&(df.image_flags==0)&(df.warning_flags==0)&(df.psf_flux/df.psf_flux_err>10)&(df.aper02_flux>0)&(df.aper04_flux>0)
df.to_csv('../cosmos/records/early.csv',index=False)
pd.DataFrame(prod,columns=['filename','source_rows','utc','sha256']).to_csv('../cosmos/records/early_products.csv',index=False)
print(df[df.good].groupby(['target','band']).size().unstack())
for i in (20186,11969,13603):
 z=get(i);x=z.hours.values;y=z.rel.values;tr=x>=0;y=y/np.median(y[tr])
 b=df[(df.target==i)&(df.good)&(df.band=='f146')]
 for mult in [1,2]:
  r=p.query('target==@i and series=="rel" and multiple==@mult').iloc[0]
  for pp in [r.train_period_hr,r.alias1_hr,r.alias2_hr]:
   _,c=fit(x,y,pp,3*mult,tr)
   pr=basis(b.hours.values,pp,3*mult)@c
   print(i,round(pp,4),len(b),np.round([np.corrcoef(pr,b[k])[0,1] for k in ('psf_flux','aper02_flux','aper04_flux')],3))
