from find16 import *
from astropy.io import fits
import re,json,hashlib
mast='https://mast.stsci.edu/api/v0.1/Download/file?uri='
base='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='
def products():
 f=V/'inputs.json'
 if f.exists():return json.loads(f.read_text())
 d={}
 for i in sorted(Path('vault15').glob('hst_17520*fits')):
  with fits.open(i) as h:
   for v in h[0].header.values():
    if isinstance(v,str) and '_flc.fits[sci,1]' in v:
     k=v.split('_')[-2]+'q_flc.fits';d[k]=i.name
 f.write_text(json.dumps(d));return d
def provenance(k):return dict(product=k,url=(V/(k+'.url')).read_text(),sha256=hashlib.file_digest((V/k).open('rb'),'sha256').hexdigest())
if __name__=='__main__':
 p=products();print(p,flush=True)
 sources13.fetch({k:mast+'mast:HST/product/'+k for k in p})
