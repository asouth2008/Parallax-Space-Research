from collect29 import *
def extra():
 for r in sites():
  if r['detector'] and r['search_pos'].startswith('202.'):yield plane,r,'m'+r['optical_element'][1:]
 for k in ['f115w','f187n','f335m','f444w','f300m']:yield cam,'jw01783-o003_t009_nircam_clear-'+k,202.469,47.195,44
 for k in ['f770w','f560w']:yield cam,'jw01783-o007_t018_miri_'+k,202.469,47.195,44
 for k in ['f182m','f210m']:yield cam,'jw03435-o001_t002_nircam_clear-'+k,202.469,47.195,44
 for tag,p in [('pn','astro-ph/0603125'),('ha','1209.2251')]:yield get,tag+'.pdf','https://arxiv.org/pdf/'+p
 for k in ['CDS/P/DSS2/red','CDS/P/DSS2/blue','CDS/P/2MASS/K']:
  yield get,k.split('/')[-1]+'.fits','https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urlencode(dict(hips=k,width=800,height=800,fov=3.8,projection='TAN',coordsys='icrs',ra=10.68471,dec=41.26875,format='fits'))
if __name__=='__main__':
 with ThreadPoolExecutor(4) as ex:list(ex.map(do,extra()))
