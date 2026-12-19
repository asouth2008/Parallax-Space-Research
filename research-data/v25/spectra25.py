from pathlib import Path
import subprocess,concurrent.futures,json,os
def download(f):
 p=Path('raw')/f
 if p.exists() and p.stat().st_size>1024:return
 prefix='https://mast.stsci.edu/'
 endpoints=['api/v0.1/Download/file?uri=mast:ROMAN/product/'] if f.startswith('r') else ['search/jwst/api/v0.1/retrieve_product?product_name=','api/v0.1/Download/file?uri=mast:JWST/product/']
 for e in endpoints:
  if not subprocess.run(['curl','--max-time','150','-fsSL',prefix+e+f,'-o',str(p)]).returncode:return
 print('Missing',f,flush=True)
if __name__=='__main__':
 Path('raw').mkdir(exist_ok=True)
 a=json.load(open('spec25.json'))['data']
 names=[r['obs_id']+'_x1d.fits' for r in a if r['proposal_id'] in ['9294','16613','5718','9425','12786']]
 names+=[r['fileSetName']+'_cat.parquet' for r in json.load(open('sites.json'))['results'] if r['program']==1097 and r['detector']]
 with concurrent.futures.ThreadPoolExecutor(6) as ex:list(ex.map(download,names))
