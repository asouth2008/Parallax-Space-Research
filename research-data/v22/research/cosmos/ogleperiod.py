import requests,concurrent.futures as cf
from pathlib import Path
u='https://ogle.astrouw.edu.pl/ogle/ogle4/OCVS/lmc/ecl/'
def fetch(n):
 try:
  r=requests.get(u+n,timeout=30);print(n,r.status_code,len(r.content),flush=True)
  if r.ok:
   rows=[s for s in r.text.splitlines() if s.startswith('OGLE-LMC-ECL-48449 ')]
   print(rows[:1] or r.text[:250],flush=True)
   if rows:
    Path('planets/ogle_'+n).write_text(rows[0]+'\n');Path('planets/ogle_'+n+'.url').write_text(u+n)
 except Exception as e:print(e)
with cf.ThreadPoolExecutor(5) as ex:list(ex.map(fetch,['ecl.dat','ecl.txt','README','ecl1.dat','phot/I/OGLE-LMC-ECL-48449.dat']))
