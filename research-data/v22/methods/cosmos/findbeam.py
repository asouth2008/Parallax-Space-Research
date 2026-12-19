from astroquery.mast import Observations
from astropy.coordinates import SkyCoord
from pathlib import Path
import astropy.units as u
from astropy.table import Table
p=Path('continuum/cw.ecsv')
if not p.exists():
 a=Observations.query_criteria(coordinates=SkyCoord(150.09344,2.20572,unit='deg'),radius=200*u.arcsec,obs_collection='JWST',instrument_name='NIRCAM/IMAGE',calib_level=3)
 a.write(p)
a=Table.read(p)
print(len(a),set(a['proposal_id']))
print(a['obs_id','s_ra','s_dec','t_min','t_max'][a['filters']=='F150W'].pformat(max_lines=40,max_width=170))
