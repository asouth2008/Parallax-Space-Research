"""Source https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/123/789&-out.all&-out.max=30000"""
import io,pandas as pd
from astropy.coordinates import SkyCoord
from pathlib import Path
x=Path('vault15/cep.tsv').read_text().split('#Table')
v=pd.concat([pd.read_csv(io.StringIO(t[t.rindex('recno\t'):]),sep='\t',skiprows=[1,2],comment='#') for t in x[2:4]]).reset_index(drop=True)
a=pd.read_csv('records/optical_stars.csv')
s=SkyCoord(v.RAJ2000.to_list(),v.DEJ2000.to_list(),unit=('hourangle','deg'))
j,d,_=SkyCoord(a.ra,a.dec,unit='deg').match_to_catalog_sky(s)
t=pd.DataFrame(dict(rank=a.index+1,nearest_in_PGF2002=v['[PGF2002]'].values[j],separation_arcsec=d.arcsec))
print(len(v),t.head(10),t.nsmallest(3,'separation_arcsec'))
t.to_csv('records/optical_cepheid_check.csv',index=False)
