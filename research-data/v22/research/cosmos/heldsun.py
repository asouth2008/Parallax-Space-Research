from parfetch import *
for n,ts in [(11,[16,17,18,20,21,22]),(12,[0,2])]:
 f=Path('sol/dec11' if n==11 else 'par/day12')
 names=sorted(set(re.findall(r'202612.._......_1024_HMII.jpg',f.read_text())))
 q={}
 for t in ts:
  k=min(names,key=lambda x:abs(int(x[9:11])*60+int(x[11:13])-t*60-52))
  for side in [1024,4096]:
   a=k.replace('1024_',str(side)+'_')
   q[a]=f'https://sdo.gsfc.nasa.gov/assets/img/browse/2026/12/{n}/'+a
 run(q)
