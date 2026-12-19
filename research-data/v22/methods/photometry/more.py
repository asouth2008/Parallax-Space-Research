from astropy.coordinates import SkyCoord
import astropy.units as u, astropy.constants as con
import pandas as pd,numpy as np, re
s=pd.read_csv('record/shortlist.csv')
coords=SkyCoord(s.ra_deg,s.dec_deg,unit='deg')
for f in ['hb','acep','t2cep']:
 name=[];pos=[]
 for l in open(f+'.dat'):
  if f=='hb': l=l.split()[0]+' '+':'.join(l.split()[2:5])+' '+':'.join(l.split()[5:8])
  m=re.search(r'(\d+:\d+:\d+\.\d+) (-\d+:\d+:\d+\.\d+)',l)
  if m:name.append(l.split()[0]);pos.append(m.groups())
 print(f,len(name))
 co=SkyCoord(*np.array(pos).T,unit=('hourangle','deg'))
 j,d,_=coords.match_to_catalog_sky(co)
 s[f+'_name']=np.array(name)[j];s[f+'_arcsec']=d.arcsec;print(d.arcsec.min())
s.to_csv('record/shortlist.csv',index=False)
for p in (13.23011,10.81949):
 print(p,((con.G*con.M_sun*(p*u.hour)**2/(4*np.pi**2))**(1/3)).to(u.R_sun))
print(coords.to_string('hmsdms',precision=2))
