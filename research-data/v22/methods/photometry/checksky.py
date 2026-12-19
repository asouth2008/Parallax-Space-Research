from astropy.coordinates import SkyCoord
import pandas as pd,numpy as np
s=pd.read_csv('record/screen.csv')
z=s[s.target.isin([20186,11969,10756,17046,17938,18534,14134,7585,22757,4280,4396,13603,9658])].copy()
for f,k,n in [('eros',3,2),('tm',0,2)]:
 lines=[l.split('\t') for l in open('extra/'+f+'.tsv') if l[0].isdigit()]
 co=SkyCoord(np.array([q[k:k+2] for q in lines],float),unit='deg')
 j,d,_=SkyCoord(z.ra_deg,z.dec_deg,unit='deg').match_to_catalog_sky(co)
 z[f+'_name']=[lines[v][n].strip() for v in j];z[f+'_arcsec']=d.arcsec
print(z[['target','eros_arcsec','tm_arcsec']])
z.to_csv('record/shortlist.csv',index=False)
