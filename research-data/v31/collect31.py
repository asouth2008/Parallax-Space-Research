from fetch31 import *
from cut29 import plane
from strip31 import camera
def fresh():
 known={r['fileSetName']for r in csv.DictReader(open('base/extract/v30/coverage.csv'))}
 return sorted([r for r in json.load(open('raw/clock.json'))['results'] if r['optical_element']=='F129' and r['detector'] and r['fileSetName'] not in known],key=lambda q:q['exposure_start_time'])
def dr():
 for r in fresh():
  n=r['fileSetName']+'_cat.parquet';yield get,n,'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+n
def visits():
 for r in json.load(open('raw/loc.json'))['results']:
  p=r['search_pos'];k=r['fileSetName']
  if not r['detector'] or r['exposure_type']!='WFI_IMAGE':continue
  if p.startswith('202.') and r['program']==1089 and r['optical_element'] in ('F062','F158'):
   north=p.startswith('202.461')
   yield plane,dict(r,search_pos='202.4617667 47.2107861' if north else '202.469 47.195'),('n' if north else 'm')+r['optical_element'][1:]
  if p.startswith('264.') and k.startswith('r0108415'):yield plane,dict(r,search_pos='264.343789 73.128312'),k
 for q in json.load(open('raw/ribbon.json'))['data']:
  if q['dataRights']=='PUBLIC' and q['obs_id'][8:12] in ('o047','o048') and q['obs_id'].endswith(('f200w','f444w')):yield camera,q['obs_id'],350.25,58.2011111111,46
def run(t):
 try:t[0](*t[1:])
 except Exception as e:print('FAILED',str(e)[:120],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4) as e,ThreadPoolExecutor(5) as f:
  a=e.map(run,visits());b=f.map(run,dr());list(a);list(b)
