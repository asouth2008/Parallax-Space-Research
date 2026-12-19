import numpy as np,pandas as pd,pyarrow.parquet as pq,glob,json,zipfile,os,hashlib
from pathlib import Path
files=sorted(glob.glob('../log/catalogs/*.parquet')+glob.glob('../photometry/data/*parquet')+glob.glob('../photometry/hold/data/*parquet')+glob.glob('../photometry/color/data/*parquet')+glob.glob('data/*parquet'),key=os.path.basename)
assert len(files)==len(set(map(os.path.basename,files)))
m=[];cols='ra dec label psf_flux psf_flux_err aper02_flux aper04_flux nn_distance warning_flags image_flags psf_flags kron_flux kron_flux_err fwhm'.split()
doc='''Sky atlas  /  Roman observation store
Load the intact ZIP in the atlas Observations panel. Each .bin entry contains one catalog, in the order of manifest.csv. Column-major little-endian arrays, each with N elements and no padding. First two fields float64 in degrees. Label and three flag columns int32. Other fields float32, fluxes in nJy, angular fields in arcseconds. No filters applied. Archive hashes refer to original source files. Use filename plus label as the detection key. The reader example runs after unpacking.\n'''
reader='''import numpy as np, csv
from pathlib import Path
def read(i):
 r=list(csv.DictReader(open("manifest.csv")))[i]
 b=Path(r["file"]).read_bytes()
 pos=0;out={}
 for k in "'''+ ' '.join(cols)+'''".split():
  dt='<f8' if k in ['ra','dec'] else '<i4' if k=='label' or k.endswith('flags') else '<f4'
  out[k]=np.frombuffer(b,dtype=dt,offset=pos,count=int(r['n']));pos+=out[k].nbytes
 assert len(b)==pos
 return out
if __name__=='__main__':print(read(0)['ra'][:4])
'''
with zipfile.ZipFile('../Sky-data.zip','w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
 z.writestr('README.txt',doc+' '.join(cols));z.writestr('read.py',reader)
 for j,f in enumerate(files):
  n=os.path.basename(f);t=pq.read_table(f,columns=cols)
  k='catalogs/%03d.bin'%j
  data=b''.join(t[c].to_numpy().astype('<f8' if c in ('ra','dec') else '<i4' if c=='label' or c.endswith('flags') else '<f4',copy=False).tobytes() for c in cols)
  z.writestr(k,data)
  info=z.getinfo(k)
  assert len(data)==len(t)*64
  dt=t.schema.metadata[b'roman.meta.coadd_info.time_mean'].decode()
  reg={'r01018':'LMC','r01008':'LMC','r01006':'LMC','r01054':'Galactic Center','r01059':'Carina','r01060':'Fornax','r01061':'Abell 3128'}[n[:6]]
  m.append(dict(field=reg,name=n,time=dt,band=n.split('_')[-2].upper(),file=k,n=len(t),start=info.header_offset+30+len(k),size=info.compress_size,original_sha256=hashlib.sha256(open(f,'rb').read()).hexdigest(),download='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='+n))
  if j%30==0:print(j,flush=True)
 d=pd.DataFrame(m);d.to_csv('records/manifest.csv',index=False);z.write('records/manifest.csv','manifest.csv')
 print(d.groupby('field').n.agg(['size','sum']),d.n.sum())
 Path('assets/obs').write_text(d[['field','name','time','band','n','start','size']].to_json(orient='records'))
with zipfile.ZipFile('../Sky-data.zip') as z:
 print(z.testzip())
