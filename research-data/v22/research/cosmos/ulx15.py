from scan15 import *
from sources13 import fetch
import sources13
sources13.V=V
import pandas as pd
base='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='
mast='https://mast.stsci.edu/api/v0.1/Download/file?uri='
def ready(k):return Table.read(V/(k+'.ecsv')).to_pandas()
def products():
 t=ready('roman');d={}
 for r in ready('webb').itertuples():
  if r.instrument_name=='NIRSPEC/IFU' or r.filters=='CH1-SHORT':d[r.dataURL.split('/')[-1]]=mast+r.dataURL
 for r in t.itertuples():
  if '_wfi' in r.fileSetName and any('_000'+str(j)+'_' in r.fileSetName for j in [1,4,7]):
   n=r.fileSetName+'_cal.asdf';d[n]=base+n
 return d
if __name__=='__main__':
 d=products();print(len(d),list(d),flush=True);fetch(d)
