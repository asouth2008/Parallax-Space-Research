from skyfetch import *
import pandas as pd,numpy as np,zipfile,io
p=Path('sky')
def inp(n):
 lines=[s for s in (p/n).read_text().splitlines() if s and not s.startswith('#')]
 return pd.read_csv(io.StringIO('\n'.join(lines[:1]+lines[3:178])),sep='\t')
d=inp('sptsv');d.Name=d.Name.str.strip()
d=d.rename(columns={'_RA':'ra','_DE':'dec'})
if __name__=='__main__':
 print(d.shape,d.isna().sum(),d.iloc[-1])
 print(d[d.Name.isin(['NGC3198','NGC7814','DDO154','NGC2403','NGC2841','NGC3109','NGC5055'])][['Name','Dist','Rdisk','RHI','ra','dec']])
 many({'gal-'+r.Name+'.jpg':'https://www.legacysurvey.org/viewer/jpeg-cutout?ra=%.5f&dec=%.5f&layer=ls-dr10&pixscale=%.3f&size=544'%(r.ra,r.dec,np.clip(r.Rdisk*13*206.265/r.Dist/544,.28,5)) for r in d.itertuples() if r.Name in 'NGC3198 NGC7814 DDO154 NGC2403 NGC2841 NGC3109 NGC5055 NGC7331 NGC6946 NGC0891 NGC1003 NGC2903 NGC2955 NGC3521 NGC4013 NGC4214 NGC4559 NGC5033 NGC5907 NGC6503 NGC7793 UGC02885 IC2574 NGC0055 NGC0300 NGC2976 NGC3877 NGC3992 NGC4088 NGC5371'.split()})
