from fetchmotion import *
from urllib.parse import urlencode
def tap(q,sv='https://gea.esac.esa.int/tap-server/tap/sync'):
 return sv+'?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q))
if __name__=='__main__':
 run({'tables.csv':tap("SELECT table_name FROM TAP_SCHEMA.tables WHERE table_name LIKE 'gaiadr4.%'"),'gaianasa':'https://exoplanetarchive.ipac.caltech.edu/docs/GaiaMission.html','dr4index':'https://cdn.gea.esac.esa.int/Gaia/gdr4/','dr4tap':tap("SELECT TOP 2 * FROM gaiadr4.exoplanet_candidates")})
