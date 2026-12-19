from pathlib import Path
import fetchmotion as fm
fm.root=Path('union');fm.root.mkdir(exist_ok=True)
run=fm.run
def roman():
 import concurrent.futures as cf
 from astroquery.mast import MastMissions
 from astropy.coordinates import SkyCoord
 import astropy.units as u
 def go(r):
  n,a,b=r
  try:
   m=MastMissions(mission='roman_wfi')
   t=m.query_region(SkyCoord(a,b,unit='deg'),radius=90*u.arcsec,limit=2500)
   if len(t):t.write('union/'+n+'.ecsv',overwrite=True)
   print(n,len(t),list(set(str(v)[:6] for v in t['fileSetName'] if '_p_' in v))[:8] if len(t) else '',flush=True)
  except Exception as e:print(n,str(e)[:100],flush=True)
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(go,[('GN',189.22,62.24),('GS',53.16,-27.8),('a2744',3.58,-30.39),('smacs',110.827,-73.455),('orion',83.82,-5.39),('carina',159.2,-58.634),('tarantula',84.68,-69.10),('jwcal',80.48,-69.50),('cosmos',150.1,2.2),('m31',10.68,41.27),('ceers',214.867,52.87),('m51',202.4696,47.195),('ngc1365',53.4015,-36.14),('sn87',83.866,-69.269),('ngc346',14.76,-72.17),('casA',350.866,58.811),('m16',274.7,-13.815)]))
if __name__=='__main__':roman()
