from astroquery.mast import MastMissions
from astropy.coordinates import SkyCoord
from astropy import units as u
from pathlib import Path
from astropy.table import Table
P=Path('vault14');P.mkdir(exist_ok=True)
sn=SkyCoord('03:41:55.511 -47:13:39.39',unit=(u.hourangle,u.deg))
def search():
 m=MastMissions(mission='roman_wfi')
 t=m.query_region(sn,radius=1*u.arcsec,limit=3000)
 t.write(P/'supernova.ecsv',overwrite=True)
 print(len(t),t.colnames); print(t['fileSetName','optical_element','productLevel'][:13])
if __name__=='__main__':search()
