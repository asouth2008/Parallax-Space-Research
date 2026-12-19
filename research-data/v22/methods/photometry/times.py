from scipy.spatial import cKDTree
import numpy as np,glob,pyarrow.parquet as pq
files=sorted(glob.glob('data/r01054*146*parquet'))
def read(f):
 t=pq.read_table(f)
 return {k:t[k].to_numpy() for k in t.column_names}
ts=[read(f) for f in files]
if __name__=='__main__':
 t=ts[6]
 for k in ['ra','dec','psf_flux','aper02_flux','aper04_flux','nn_distance','image_flags','warning_flags','psf_flags','x_centroid','y_centroid','fwhm','is_extended']:
  print(k,np.nanpercentile(t[k].astype(float),[0,10,50,90,100]),np.isfinite(t[k]).sum())
 print(t['ra'][:4],t['ra_centroid'][:4],t['ra_psf'][:4])
def xy(t):return np.c_[(t['ra']-266.4)*3148,(t['dec']+29)*3600]
def match():
 a=xy(ts[5]);ds=[];js=[]
 for t in ts:
  q=xy(t);tr=cKDTree(q)
  d,i=tr.query(a); shift=np.median((q[i]-a)[d<.25],axis=0)
  d,i=tr.query(a+shift)
  ds.append(d);js.append(i)
 return np.array(ds).T,np.array(js).T
ds,idx=match()
def get(k):return np.stack([t[k][i] for t,i in zip(ts,idx.T)],1)
