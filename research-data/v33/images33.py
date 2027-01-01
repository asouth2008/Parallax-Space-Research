"""Sky selection as of 2027-01-01 00:33 UTC. Positive weights for measured Webb crops."""
from fetch33 import *
from strip31 import camera
from cut29 import plane
def read(k):
 d=json.load(open('raw/'+k+'.json'));return d.get('data',d.get('results'))
def web():
 for r in sorted(read('webb'),key=lambda r: r['proposal_id'] not in ['9637','7345']):
  if r['dataRights']!='PUBLIC':continue
  x,y=r['s_ra'],r['s_dec'];u=r['proposal_id'];b=r['filters'];k=r['obs_id']
  if u=='9637':yield camera,k,x,y,19
  if u in ['7345','9371']and b in ['F115W','F200W','F277W','F356W']:yield camera,k,x,y,46
  if u=='9622'and 'o009' in k and 'miri' in k:yield camera,k,x,y,43
  if u=='12537'and 'o009' in k:yield camera,k,x,y,17
  if 'Mortar'in r['target_name']and k[9:12]in ['001','003']and 'miri' in k and b in ['F770W','F2100W']:yield camera,k,x,y,40
def romans():
 for r in read('roman'):
  k=r['fileSetName']
  if k.startswith('r0109803001001001') and int(k[21:25]) in [1,96,172,212]or k.startswith('r0104207004001')and r['exposure_start_time']>='2026-12-30':
   yield plane,dict(r,search_pos=str(r['ra'])+' '+str(r['dec'])),k
def catalogs():
 for r in read('roman'):
  k=r['fileSetName']
  if k.startswith('r0109803001001001')and int(k[21:25])%3==1:
   n=k+'_cat.parquet';yield get,n,'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+n
def links():
 for k,u in [('chandra','https://arxiv.org/pdf/1002.1839'),('psj1','https://arxiv.org/pdf/1911.12123'),('psj2','https://arxiv.org/pdf/2309.04285'),('psj3','https://arxiv.org/pdf/2611.08633'),('psj4','https://arxiv.org/pdf/2206.09266'),('jvla','https://sundog.stsci.edu/m33/'),('vlalist','https://sundog.stsci.edu/m33/images/'),('low','https://www.lowell.edu/users/massey/lgsurvey/'),('low1','https://www2.lowell.edu/users/massey/lgsurvey/index.html'),('low2','https://www2.lowell.edu/users/massey/lgsurvey/M33/'),('vis','https://www.stsci.edu/jwst-program-info/visits/?program=8527')]:yield get,k,u
 for name,ra,dec in [('ps',26.7923529167,46.51180833),('a370',39.97535417,-1.57826667)]:
  for m in ['HST','JWST']:yield get,*jw(name+m,ra,dec,m,.003)
 yield get,'paws-cube.gz','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/paws-pdbi+30m-12co10-1as-cube.fits.gz',[],420
def run(t):
 try:t[0](*t[1:])
 except Exception as e:print('SKIP',str(t[1])[:50],type(e).__name__,str(e)[:90],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(5)as a,ThreadPoolExecutor(3)as b,ThreadPoolExecutor(4)as c,ThreadPoolExecutor(4)as d:
  p=a.map(run,web());q=b.map(run,romans());s=c.map(run,links());t=d.map(run,catalogs());list(p);list(q);list(s);list(t)
