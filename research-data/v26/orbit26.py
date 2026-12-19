"""Observer geometry at the on-source cube midpoint, Horizons apparent light-time solution."""
from urllib.parse import urlencode
import json,subprocess
from pathlib import Path
def fetch(center):
 p=Path('raw',center+'.json')
 q=dict(format='json',COMMAND="'C/2025 N1'",CENTER="'"+center+"'",EPHEM_TYPE="'OBSERVER'",TLIST="'2026-11-05 18:16:51'",CSV_FORMAT="'YES'",QUANTITIES="'1,19,20,43'",EXTRA_PREC="'YES'",OBJ_DATA="'YES'")
 u='https://ssd.jpl.nasa.gov/api/horizons.api?'+urlencode(q)
 if not p.exists():subprocess.run(['curl','-fsSL','--max-time','100',u,'-o',str(p)],check=True)
 j=json.load(open(p));print(center,j.get('error') or j['result'].split('$$SOE')[0][-410:]+j['result'].split('$$SOE')[-1][:200],flush=True)
 return u
if __name__=='__main__':
 for center in ['@-170','500@399']:fetch(center)
