import json,subprocess
from pathlib import Path
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
def get(k,url,timeout=120):
 p=Path(k)
 if p.exists():return
 tmp=p.with_suffix(p.suffix+'.tmp')
 try:
  subprocess.run(['curl','-fsSL','--max-time',str(timeout),url,'-o',str(tmp)],check=True)
  tmp.rename(p)
  print(k,p.stat().st_size,flush=True)
 except Exception as e:print('failed',k,str(e)[:110],flush=True)
def tap(q,svc='https://dc.zah.uni-heidelberg.de/tap/sync',fmt='csv'):
 return svc+'?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT=fmt,MAXREC=250000,QUERY=q))
def gaia():
 targets=[('E',314.54,43.78,.40),('W',312.83,44.27,.18)]
 for key,ra,dec,r in targets:
  q=f"""SELECT a.source_id,a.ra,a.dec,a.pmra,a.pmdec,a.parallax,a.parallax_error,a.ruwe,a.phot_g_mean_mag as g,a.phot_bp_mean_mag as bp,a.phot_rp_mean_mag as rp,b.r_med_geo as d,b.r_lo_geo as lo,b.r_hi_geo as hi,x.teff,x.logg,x.fe_h,x.ext,x.err_ext,x.err_teff,x.quality_flags as flags,x.teff_confidence as conf FROM gaia.dr3lite AS a LEFT OUTER JOIN gedr3dist.main AS b ON a.source_id=b.source_id LEFT OUTER JOIN xpparams.main AS x ON a.source_id=x.source_id WHERE 1=CONTAINS(POINT('ICRS',a.ra,a.dec),CIRCLE('ICRS',{ra},{dec},{r}))"""
  yield 'raw/'+key+'40.csv',tap(q)
if __name__=='__main__':
 with ThreadPoolExecutor(5) as ex:list(ex.map(lambda x:get(*x,timeout=210),gaia()))
