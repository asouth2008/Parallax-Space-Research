import re,cv2,pandas as pd,numpy as np
from newbands import *
q=pd.read_csv('records/cosmos_depth.csv');t=Table.read(P/'cw.ecsv')
def inside(s):
 g=np.zeros(len(q),bool)
 for part in str(s).split('POLYGON')[1:]:
  v=np.array(re.findall('[0-9]+[.][0-9]+',part),dtype=np.float32).reshape(-1,2)
  g|=np.array([cv2.pointPolygonTest(v,(a,b),False)>=0 for a,b in zip(q.w_ra,q.w_dec)])
 return g
if __name__=='__main__':
 for r in t:
  if r['filters'] not in ['F150W','F115W','F200W','F277W','F444W']:continue
  g=inside(r['s_region'])
  if sum(g)>5:print(r['obs_id'],sum(g),np.where(g[:4])[0],int(r['t_min']))
