from astroquery.mast import MastMissions
from astropy.coordinates import SkyCoord
import astropy.units as u
import sys
m=MastMissions(mission='roman_wfi')
pre=sys.argv[1]
t=m.query_region(SkyCoord(float(sys.argv[2]),float(sys.argv[3]),unit='deg'),radius=3*u.arcsec,limit=2000)
t.write(pre+'mast.ecsv',overwrite=True)
s=t[['_p_' in l for l in t['fileSetName']]]
print(s['fileSetName','optical_element','productLevel'])
p=m.get_product_list(s);p.write(pre+'products.ecsv',overwrite=True)
