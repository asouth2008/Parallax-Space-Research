from fetchmotion import *
from urllib.parse import urlencode
def getorbit(m):
 center=str(m)[0]+'99'
 x=dict(COMMAND=str(m),CENTER='500@'+center,MAKE_EPHEM='YES',EPHEM_TYPE='VECTORS',START_TIME='2026-01-01',STOP_TIME='2026-05-01',STEP_SIZE='4 h',REF_PLANE='ECLIPTIC',VEC_TABLE='2',OUT_UNITS='KM-S',CSV_FORMAT='YES',VEC_CORR='NONE',VEC_LABELS='NO',OBJ_DATA='NO')
 return 'https://ssd.jpl.nasa.gov/api/horizons.api?format=text&'+urlencode({k:"'"+v+"'" for k,v in x.items()})
moons=[501,502,503,504,602,604,606,801,301,401,402,703]
if __name__=='__main__':
 for m in moons:
  k='jpl%d.vec'%m
  if not (root/k).exists():fetch((k,getorbit(m)))
