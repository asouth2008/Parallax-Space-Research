from sweep27 import *
from gaia27 import get
def ids():
 return sorted(set(x['obs_id'] for x in json.load(open('tess.json'))['data'] if x['obs_id'].startswith('tess') and x['obs_id'].endswith('-s') and x['dataRights']=='PUBLIC'))
def url(i):return 'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/'+i+'_lc.fits'
if __name__=='__main__':
 fetch(('tess',caom('TESS',target_name=['402026209'])))
 print(ids(),flush=True)
 with ThreadPoolExecutor(4) as ex:list(ex.map(lambda i:get('raw/'+i+'_lc.fits',url(i)),ids()))
