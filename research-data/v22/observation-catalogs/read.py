import numpy as np, csv
from pathlib import Path
def read(i):
 r=list(csv.DictReader(open("manifest.csv")))[i]
 b=Path(r["file"]).read_bytes()
 pos=0;out={}
 for k in "ra dec label psf_flux psf_flux_err aper02_flux aper04_flux nn_distance warning_flags image_flags psf_flags kron_flux kron_flux_err fwhm".split():
  dt='<f8' if k in ['ra','dec'] else '<i4' if k=='label' or k.endswith('flags') else '<f4'
  out[k]=np.frombuffer(b,dtype=dt,offset=pos,count=int(r['n']));pos+=out[k].nbytes
 assert len(b)==pos
 return out
if __name__=='__main__':print(read(0)['ra'][:4])
