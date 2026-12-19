from astroquery.mast import MastMissions,Observations
from astropy.coordinates import SkyCoord
from astropy import units as u
from pathlib import Path
from astropy.table import Table
import sys
V=Path('vault15')
p=SkyCoord('00:55:04.86 -37:41:43.7',unit=(u.hourangle,u.deg))
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='roman':
  t=MastMissions(mission='roman_wfi').query_region(p,radius=2*u.arcsec,limit=3000)
 elif mode=='webb':
  t=Observations.query_criteria(obs_collection='JWST',proposal_id='3738')
 elif mode=='n300':
  t=Observations.query_criteria(coordinates=p,radius='0.13 deg',obs_collection='JWST')
 else:t=Observations.query_criteria(coordinates=p,radius='0.001 deg',obs_collection='HST')
 t.write(V/(mode+'.ecsv'),overwrite=True);print(len(t),t.colnames)
 if mode=='roman':print(t['fileSetName','optical_element','productLevel'][:12])
 else:print(t['obs_id','filters'][:10])
