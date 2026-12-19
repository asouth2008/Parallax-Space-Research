# Optional full archive retrieval for exact reprocessing. Requires multiple GB.
import pandas as pd,os,hashlib,subprocess,sys
from pathlib import Path
d=pd.read_csv('record/products.csv')
def download(url,dest,sha=None):
 dest=Path(dest)
 dest.parent.mkdir(parents=True,exist_ok=True)
 if not dest.exists():
  tmp=Path(str(dest)+'.part')
  subprocess.run(['curl','-fsSL','--retry','2',url,'-o',str(tmp)],check=True)
  if sha and hashlib.sha256(tmp.read_bytes()).hexdigest()!=sha:raise ValueError('Archive version mismatch '+str(dest))
  tmp.rename(dest)
 if sha and hashlib.sha256(dest.read_bytes()).hexdigest()!=sha:raise ValueError('Verify '+str(dest))
if '--catalogs' in sys.argv:
 for r in d.itertuples():
  root='data/' if r.table_no<138 else 'hold/data/' if r.table_no<156 else 'color/data/'
  download(r.download,root+r.filename,r.sha256_archive_file)
if '--images' in sys.argv:
 for r in pd.read_csv('record/images.csv').itertuples():download(r.url,'data/'+r.product)
if '--references' in sys.argv:
 for k in ['acep','hb','ecl','dsct','cep','t2cep','rrlyr']:
  download('https://www.astrouw.edu.pl/ogle/ogle4/OCVS/lmc/'+k+'/ident.dat',k+'.dat')
 for k,src,suffix in [('var','I/358/vclassre','10000'),('vsx','B/vsx/vsx','100000&-out.all')]:
  download('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+src+'&-c=80.4%20-69.57&-c.rm=9&-out.max='+suffix,k+'.tsv')
 for line in open('queries'):
  k,u=line.split()
  if k in ['eros.tsv','tm.tsv']:download(u,'extra/'+k)
 download('https://cdn.esawebb.org/archives/images/large/weic2205a.jpg','jw.jpg')
