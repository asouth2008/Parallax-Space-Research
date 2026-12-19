from extra20 import *
import requests
def queries():
 a={}
 for k in ['399','599','10','501','check']:
  p=dict(format='text',COMMAND="'"+('501' if k=='check' else k)+"'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'VECTORS'",CENTER="'500@0'",START_TIME="'2025-12-30'",STOP_TIME="'2027-01-03'",STEP_SIZE="'1 d'",CSV_FORMAT="'YES'",VEC_TABLE="'2'",VEC_CORR="'NONE'",OUT_UNITS="'KM-S'")
  if k=='501':p.update(CENTER="'500@599'",STEP_SIZE="'2 h'")
  if k=='check':
   for b in ['VEC_TABLE','VEC_CORR','OUT_UNITS']:del p[b]
   p.update(EPHEM_TYPE="'OBSERVER'",CENTER="'500@399'",START_TIME="'2026-01-01'",STOP_TIME="'2026-12-31'",QUANTITIES="'20,21'",EXTRA_PREC="'YES'")
  a['sun'+k+'.txt']=requests.Request('GET','https://ssd.jpl.nasa.gov/api/horizons.api',params=p).prepare().url
 return a
if __name__=='__main__':sources13.fetch(queries())
