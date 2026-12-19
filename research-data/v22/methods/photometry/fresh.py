import pyarrow.parquet as pq
from stars import *
from astropy.table import Table
import os
import datetime as dt
from scipy.spatial import cKDTree
os.makedirs('record',exist_ok=True)
samp=list(dict.fromkeys(leads+[14133,7584,22756,9657,23637,24389]+list(ii[best[:75]])))
refs={}
for i in samp:
 d=np.linalg.norm(pos-pos[i],axis=1)
 flux=np.nanmedian(v['psf_flux'],axis=1)
 refs[i]=np.where((d<55)&(d>2)&(flux<flux[i]*1.8)&(flux>flux[i]/1.8)&(ok.sum(1)>=29)&(v['nn_distance'][:,0]>.6))[0]
original=set(r['filename'] for r in Table.read('Kproducts.ecsv'))
metrics=['psf_flux','aper02_flux','aper04_flux']
baseline={k:np.nanmedian(v[k],axis=1) for k in metrics}
def process():
 ans=[]
 for f in sorted(glob.glob('../cosmos/data/r01018*parquet')):
  try:t=pq.read_table(f,columns=['ra','dec','label','psf_flags','image_flags','warning_flags','psf_flux_err','nn_distance']+metrics)
  except Exception as e: print(f,e,flush=True);continue
  tm=t.schema.metadata[b'roman.meta.coadd_info.time_mean'].decode()
  a={k:t[k].to_numpy() for k in t.column_names}
  q=xy(a['ra'],a['dec']);tree=cKDTree(q);d,j=tree.query(pos)
  d,j=tree.query(pos+np.median((q[j]-pos)[d<.1],0))
  good=(d<.08)&(a['psf_flags'][j]==0)&(a['image_flags'][j]==0)&(a['warning_flags'][j]==0)&(a['nn_distance'][j]>.45)&(a['psf_flux'][j]/a['psf_flux_err'][j]>15)
  for k in metrics:good&=a[k][j]>0
  z=np.array([a[k][j]/baseline[k] for k in metrics])
  for i in samp:
   use=refs[i][good[refs[i]]]
   if len(use)<12 or not good[i]:continue
   cc=z[:,use];cor=np.median(cc,1)
   err=1.4826*np.median(abs(cc/cor[:,None]-1),1)
   ans.append([i+1,os.path.basename(f),tm,(dt.datetime.fromisoformat(tm)-dt.datetime.fromisoformat(v['times'][0])).total_seconds()/3600,int(os.path.basename(f) in original),a['label'][j[i]],d[i],len(use),*[a[k][j[i]] for k in metrics],*(z[:,i]/cor),*err])
 with open('../cosmos/records/extra.csv','w') as f:
  w=csv.writer(f);w.writerow('target file utc hours discovery label distance_arcsec controls psf_njy ap02_njy ap04_njy psf_rel ap02_rel ap04_rel psf_control_mad ap02_control_mad ap04_control_mad'.split());w.writerows(ans)
if __name__=='__main__':process()
