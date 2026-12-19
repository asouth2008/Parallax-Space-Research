from grid import *
from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree
sc=pd.read_csv('record/shortlist.csv')
a=np.load('lc.npz')
pos=np.c_[(a['ra'][:,0]-80.4)*1255,(a['dec'][:,0]+69.57)*3600]
rows=[]
for i in [20186,11969,10756,18534,17046,17938,14134,7585,22757]:
 z=get(i);s=z[z.hours>=0];u=z[z.hours<0]
 print(i,len(s),round(s.rel.min(),2),round(s.rel.max(),2),s.loc[s.rel.idxmin()].utc,round(s.ap02_control_mad.median(),3),s.controls.min())
 d=np.linalg.norm(pos-pos[i-1],axis=1)
 for j in np.argsort(d)[:9]:
  f=a['aper02_flux'][j].astype(float); k=(a['ds'][j]<.08)&(f>0)
  g=a['aper02_flux'][i-1]
  if k.sum()<5:continue
  rows.append([i,j+1,d[j],k.sum(),np.median(f[k]),np.corrcoef(g[k],f[k])[0,1],(np.percentile(f[k],90)-np.percentile(f[k],10))/np.median(f[k])])
df=pd.DataFrame(rows,columns='target neighbor separation_arcsec epochs median_nJy r span_10_90_rel'.split())
df.to_csv('record/neighbors.csv',index=False)
print(df.iloc[:18].round(3).to_string(index=False))
