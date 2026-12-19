import numpy as np
from pairget import *
from binary import near
q={}
for i in [4001,4625,1119,89,4633,954,990,1624,4176,4201,1053,2197,1723,294,2241,3474,5800]:
 s=near.loc[i];x=s.ra0-26*s.pmRA/3.6e6/np.cos(np.radians(s.de0));y=s.de0-26*s.pmDec/3.6e6
 for j,kind in enumerate(['poss1_red','poss2ukstu_red','poss2ukstu_blue','poss2ukstu_ir']):
  if s.dec<-30 and j==0:kind='ukstu_red'
  q[f'{i}_{j}.fits']=f'https://archive.stsci.edu/cgi-bin/dss_search?v={kind}&r={x:.7f}&d={y:.7f}&e=J2000&h=6&w=6&f=fits&c=none&fov=NONE'
run({k:v for k,v in q.items() if not Path('pair',k).exists()})
