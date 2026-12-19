from solget import *
import re
q={}
days=[6,7,8,9,10,11]
def url(n):return 'https://sdo.gsfc.nasa.gov/assets/img/browse/2026/12/%02d/'%n
fm.run({'dec%d'%n:url(n) for n in days})
for i in days:
 f=Path('sol/dec'+str(i))
 if f.exists():
  L=re.findall('href="(202612.._......_1024_HMII.jpg)"',f.read_text())
  if L:
   a=min(L,key=lambda v:abs(int(v[9:15])-120000));q[a]=url(i)+a
fm.run(q)
