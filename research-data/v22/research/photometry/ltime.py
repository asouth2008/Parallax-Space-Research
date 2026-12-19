import numpy as np,glob,pyarrow.parquet as pq,datetime as dt
from scipy.spatial import cKDTree
from astropy.table import Table
files=sorted("data/"+z["filename"] for z in Table.read("Kproducts.ecsv") if z["file_suffix"]=="_cat")
cols='ra dec label x_centroid y_centroid nn_distance warning_flags image_flags psf_flags psf_flux psf_flux_err aper02_flux aper04_flux aper08_flux fwhm'.split()
def read(f):
 t=pq.read_table(f,columns=cols)
 return {k:t[k].to_numpy() for k in cols}
def xy(t):return np.c_[(t['ra']-80.4)*1255,(t['dec']+69.57)*3600]
times=[pq.read_schema(f).metadata[b'roman.meta.coadd_info.time_mean'].decode() for f in files]
h=np.array([(dt.datetime.fromisoformat(v)-dt.datetime.fromisoformat(times[0])).total_seconds()/3600 for v in times])
t=read(files[0]);a=xy(t);out={k:[] for k in cols};ds=[]
for f in files:
 z=read(f);q=xy(z);tree=cKDTree(q);d,j=tree.query(a);s=np.median((q[j]-a)[d<.1],0);d,j=tree.query(a+s);ds.append(d)
 for k in cols:out[k].append(z[k][j])
v={k:np.stack(l,axis=1) for k,l in out.items()}
np.savez_compressed('lc.npz',h=h,times=times,ds=np.array(ds).T,**v)
