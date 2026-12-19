from parfetch import *
from gaiaquery import tap
import pandas as pd,numpy as np
stars=pd.read_csv('records/near.csv').set_index('id')
if __name__=='__main__':
 q={}
 for n,hours in [(11,[16,20,23.8]),(12,[2,4])]:
  f=Path('sol/dec11' if n==11 else 'par/day12')
  names=sorted(set(re.findall(r'202612.._......_1024_HMII.jpg',f.read_text())))
  for t in hours:
   k=min(names,key=lambda x:abs(int(x[9:11])+int(x[11:13])/60-t))
   q[k]=f'https://sdo.gsfc.nasa.gov/assets/img/browse/2026/12/{n}/'+k
 run(q)
 q={}
 for idx in [723,2674,2914,5217,3591,1304,5688]:
  s=stars.loc[idx]
  x=s.ra-40*s.pmRA/3.6e6/np.cos(np.radians(s.dec));y=s.dec-40*s.pmDec/3.6e6
  for n,kind in enumerate(['poss1_red','poss2ukstu_red','poss2ukstu_blue']):
   if s.dec<-30:kind=['ukstu_red','poss2ukstu_red','poss2ukstu_blue'][n]
   q[str(idx)+'_'+str(n)+'.fits']=f'https://archive.stsci.edu/cgi-bin/dss_search?v={kind}&r={x:.7f}&d={y:.7f}&e=J2000&h=13&w=13&f=fits&c=none&fov=NONE'
 for j,dr in enumerate(['gaiadr3','gaiadr4']):
  q[dr+'.csv']=tap("SELECT TOP 12000 source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmdec,radial_velocity,radial_velocity_error,ruwe,phot_g_mean_mag FROM "+dr+".gaia_source WHERE parallax>38 AND parallax_over_error>20 AND radial_velocity IS NOT NULL")
 run(q)
