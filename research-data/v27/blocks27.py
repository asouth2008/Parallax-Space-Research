"""Spatial sensitivity. Pass a directory containing the v27 CSV outputs."""
import numpy as np,sys,csv
from pathlib import Path
from scipy.stats import spearmanr
from scipy.optimize import linear_sum_assignment
root=Path(sys.argv[1])
def read(name):return np.genfromtxt(root/(name+'.csv'),names=True,dtype=None,encoding='utf-8',delimiter=',')
cells=read('cells');stars=read('stars');ip=read('iphas')
stats=[]
for key in 'EW':
 x=cells[(cells['field']==key)&(cells['samples']>=3420)]
 g=stars[stars['field']==key]
 p=ip[ip['field']==key];v=np.unique(g['voxel']);v=v[v>=0]
 delta=p['a3'][v]-p['a1'][v]
 for length in [3,5]:
  def block(q):
   return ((q//100-20)//length)*100+(q%100-20)//length
  j=block(x['cell']);k=block(g['cell'])
  leave=[spearmanr(x['n'][j!=i]/x['samples'][j!=i],x['color'][j!=i]).statistic for i in np.unique(j)]
  a=g['hi']<650;b=(g['lo']>=650)&(g['hi']<950)
  def diff(col):return abs(g[col][a,None]-g[col][b])
  cost=np.maximum.reduce([diff('teff')/450,diff('logg')/.55,diff('g')/1.25])
  cost[(k[a,None]!=k[b])|(cost>1)]=1000
  i,h=linear_sum_assignment(cost);ok=cost[i,h]<1000
  change=g['ext'][b][h[ok]]-g['ext'][a][i[ok]]
  stats.append([key,2*length,len(leave),min(leave),max(leave),len(change),np.median(change) if len(change) else '',sum(change>0),len(v),np.median(delta),sum(delta>0)])
with open(root/'blocks.csv','w') as fp:
 w=csv.writer(fp);w.writerow('field arcmin blocks minRho maxRho pairs nearMinusFront positive voxels medianA3minusA1 increasing'.split());w.writerows(stats)
