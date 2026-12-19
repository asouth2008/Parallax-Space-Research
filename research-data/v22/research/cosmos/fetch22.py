from pathlib import Path
import sources13,requests,time
V=Path('vault22');sources13.V=V
def query(k):
 p=dict(format='text',COMMAND="'"+k+"'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'VECTORS'",CENTER="'500@0'",START_TIME="'2025-12-25'",STOP_TIME="'2028-01-08'",STEP_SIZE="'2 d'",CSV_FORMAT="'YES'",VEC_TABLE="'2'",VEC_CORR="'NONE'",OUT_UNITS="'KM-S'")
 return requests.Request('GET','https://ssd.jpl.nasa.gov/api/horizons.api',params=p).prepare().url
if __name__=='__main__':
 urls={'gw.json':'https://gwosc.org/eventapi/json/GWTC/','gw5.json':'https://gwosc.org/eventapi/json/GWTC-5.0/'}
 urls.update({'v'+k+'.txt':query(k) for k in ['-31','399','10','-32','-98','-23','-24']})
 for k,v in urls.items():
  sources13.get((k,v))
 for k,v in urls.items():
  if not (V/k).exists():sources13.get((k,v.replace('NO','YES',1)))
