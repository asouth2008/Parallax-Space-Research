from fetch21 import *
def sky():
 for n in ['1I','2I','3I']:
  p=dict(format='text',COMMAND="'"+n+"'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'OBSERVER'",CENTER="'500@399'",START_TIME="'2026-12-12'",STOP_TIME="'2026-12-13'",STEP_SIZE="'1 d'",CSV_FORMAT="'YES'",QUANTITIES="'1,20,21'",ANG_FORMAT="'DEG'",EXTRA_PREC="'YES'")
  u=requests.Request('GET','https://ssd.jpl.nasa.gov/api/horizons.api',params=p).prepare().url
  sources13.get(('earth'+n+'.txt',u))
if __name__=='__main__':sky()
