from astroquery.mast import MastMissions
from astropy.coordinates import SkyCoord
import astropy.units as u
from astropy.table import Table
import pandas as pd, numpy as np
m=MastMissions(mission='roman_wfi')
for name,ra,dec in [('l20186',80.45842053,-69.621251),('l11969',80.40939615,-69.607537)]:
 try:
  t=m.query_region(SkyCoord(ra,dec,unit='deg'),radius=1*u.arcsec,limit=6000)
  print(len(t),t.colnames);t.write('planets/'+name+'.ecsv',overwrite=True)
  k=t[['_p_' in s for s in t['fileSetName']]]
  print(len(k));print(k['fileSetName','optical_element','productLevel'][:3])
 except Exception as e:print(str(e)[:230])
