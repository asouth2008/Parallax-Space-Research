from galaxy18 import *
import requests
def links():
 a={}
 for k in [1,2,4,10,136199,136108]:
  params=dict(format='text',COMMAND="'"+str(k)+";'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'OBSERVER'",CENTER="'500@399'",START_TIME="'2026-12-12 00:00'",STOP_TIME="'2026-12-12 00:01'",STEP_SIZE="'1 m'",QUANTITIES="'1,20,21'",ANG_FORMAT="'DEG'",EXTRA_PREC="'YES'",CSV_FORMAT="'YES'")
  a['hor'+str(k)+'.txt']=requests.Request('GET','https://ssd.jpl.nasa.gov/api/horizons.api',params=params).prepare().url
 return a
if __name__=='__main__':sources13.fetch(links())
