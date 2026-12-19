"""Update the public-data snapshot from a clean directory."""
from pathlib import Path
import subprocess,json,csv,hashlib,sys
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def get(k,u,a=[],mx=180):
 p=Path('raw')/k
 if not p.exists():
  q=p.with_suffix(p.suffix+'.tmp')
  try:subprocess.run(['curl','-fsSL','--max-time',str(mx),*a,u,'-o',str(q)],check=True)
  except Exception as e:print('FAILED',k,str(e)[:110],flush=True);return
  q.rename(p)
 print(k,p.stat().st_size,flush=True)
 return p
mast='https://mast.stsci.edu/api/v0/invoke'
def caom(ra,dec,r=.00015):
 return mast,['--data-urlencode','request='+json.dumps(dict(service='Mast.Caom.Cone',format='json',params=dict(ra=ra,dec=dec,radius=r),pagesize=25000,page=1))]
def gaia(ra,dec,r):
 q=f"""SELECT a.source_id,a.ra,a.dec,a.pmra,a.pmdec,a.parallax,a.parallax_error,a.ruwe,a.phot_g_mean_mag as g,b.r_med_geo as d,b.r_lo_geo as lo,b.r_hi_geo as hi FROM gaia.dr3lite AS a LEFT OUTER JOIN gedr3dist.main AS b ON a.source_id=b.source_id WHERE 1=CONTAINS(POINT('ICRS',a.ra,a.dec),CIRCLE('ICRS',{ra},{dec},{r}))"""
 return 'https://dc.zah.uni-heidelberg.de/tap/sync?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=50000,QUERY=q))
def horizons(center,site=None):
 q=dict(COMMAND='599',CENTER=center,START_TIME='2027-12-07 04:00',STOP_TIME='2027-12-07 07:00',STEP_SIZE='1m',QUANTITIES='1,4,12,13,14,17,19,20,21,23,24',ANG_FORMAT='DEG',EXTRA_PREC='YES',CSV_FORMAT='YES',OBJ_DATA='NO')
 if site:q.update(COORD_TYPE='GEODETIC',SITE_COORD=site)
 return 'https://ssd.jpl.nasa.gov/api/horizons.api?format=text&'+urlencode({k:"'"+v+"'" for k,v in q.items()})
def survey():
 for k,x,y in [('orion',83.80565,-5.34855),('qso',175.984812,2.998551),('carina',159.213,-57.624),('abell',51.9,-52.55)]:
  yield k+'.json',*caom(x,y)
  if k in ['orion','qso']:yield k+'.csv',gaia(x,y,.044 if k=='orion' else .009)
 yield 'bally.pdf','https://arxiv.org/pdf/1502.04711'
 yield 'earth.txt',horizons('500@399')
 yield 'palma.txt',horizons('coord@399','-17.89,28.76,2.33')
 yield 'green.txt',horizons('coord@399','0,51.4779,0.046')
 yield 'qso.fits','https://www.legacysurvey.org/viewer/fits-cutout?ra=175.984812&dec=2.998551&layer=ls-dr10&pixscale=0.262&size=180&bands=grz'
 yield 'ps.txt','https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra=175.984812&dec=2.998551&filters=gri'
if __name__=='__main__':
 with ThreadPoolExecutor(5) as pool:list(pool.map(lambda x:get(*x),survey()))
