from solget import *
import re
q={}
for i in range(6,12):
 s=Path('sol/index'+str(i)).read_text()
 for typ in ['HMII','HMIIC']:
  L=re.findall('href="(202405.._......_1024_'+typ+'.jpg)"',s)
  if L:
   a=min(L,key=lambda v:abs(int(v[9:15])-120000));print(a);q[a]=d(i)+a
   break
fm.run(q)
