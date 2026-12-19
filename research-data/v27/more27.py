from gaia27 import *
def urls():
 v='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'
 for key,ra,dec in [('E',314.54,43.78),('W',312.83,44.27)]:
  yield key+'.tsv',v+urlencode({'-source':'J/MNRAS/443/2907/amap','-out.max':10000,'-c':f'{ra} {dec}','-c.rd':.75})
 for i in ['2','7']:
  yield f't{i}',f'https://content.cld.iop.org/journals/0004-637X/899/2/128/revision1/apjaba19at{i}_mrt.txt'
 yield 'exo.csv','https://exoplanetarchive.ipac.caltech.edu/TAP/sync?'+urlencode({'query':"select pl_name,tic_id,ra,dec,pl_orbper,pl_orbpererr1,pl_tranmid,pl_tranmiderr1,pl_trandur,pl_trandep,pl_refname from ps where pl_name='WASP-4 b'",'format':'csv'})
 for j in json.load(open('mast.json'))['data']:
  if j['dataRights']=='PUBLIC' and ((j['proposal_id']=='7457' and 'ch1-medium' in j['obs_id']) or j['proposal_id']=='9294'):
   nm=j['obs_id']+('_s3d.fits' if 'ch1-' in j['obs_id'] else '_i2d.fits')
   yield nm,'https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name='+nm
if __name__=='__main__':
 with ThreadPoolExecutor(6) as pool:list(pool.map(lambda t:get('raw/'+t[0],t[1]),urls()))
