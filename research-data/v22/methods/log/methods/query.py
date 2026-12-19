from astroquery.mast import MastMissions
import astropy.units as u
from astropy.coordinates import SkyCoord
m=MastMissions(mission='roman_wfi')
print(m.get_column_list()['name'].tolist()[:60],flush=True)
t=m.query_region(SkyCoord(52.34773,-52.66048,unit='deg'),radius=3*u.arcsec,limit=2000)
print(len(t),t.colnames,t[:2]);t.write("mast.ecsv",overwrite=True)
