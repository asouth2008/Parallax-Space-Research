from astroquery.mast import MastMissions
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.table import Table
import sys
m=MastMissions(mission="roman_wfi")
for pre,ra,dec in [('Abell',52.5,-52.596),('Fornax',50.6738,-37.2082)]:
 t=m.query_region(SkyCoord(ra,dec,unit='deg'),radius=.5*u.deg,limit=5000)
 s=t[['_p_' in l for l in t['fileSetName']]]
 print(pre,len(t),len(s),set(s['program']),flush=True)
 s.write(pre+'.ecsv',overwrite=True)
