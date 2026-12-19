from solget import *
import re
q={}
days=[2,3,4,5,12,13]
fm.run({'index%d'%n:d(n) for n in days})
for i in days:
 f=Path('sol/index'+str(i))
 if f.exists():
  L=re.findall('href="(202405.._......_1024_HMII.jpg)"',f.read_text())
  if L:
   a=min(L,key=lambda v:abs(int(v[9:15])-120000));q[a]=d(i)+a
fm.run(q)
