from pathlib import Path
import json,base64
import pandas as pd,numpy as np
from PIL import Image
from astropy.io.fits import Header
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
from astropy import units as u
def encode(p):return 'data:image/jpeg;base64,'+base64.b64encode(p.read_bytes()).decode()
t=pd.read_csv('records/pantheon_events.csv')
hosts={'2007sw':'UGC 7228','2013fa':'NGC 6956','1994M':'NGC 4493'}
records=[];results=[]
for name,g in t[t.sibling.notna()].groupby('candidate'):
 a,b=g.sort_values('PKMJD').iloc[0],g.sort_values('PKMJD').iloc[-1]
 c=SkyCoord([a.ra,b.ra],[a.dec,b.dec],unit='deg')
 delta=c[0].separation(c[1])
 panels={}
 for k in ['dss','pan']:
  path=Path('flash/'+a.aliases+'-'+k+'.jpg')
  img=Image.open(path);w=WCS(Header.fromstring(img.info['comment'].decode()))
  x,y=w.world_to_pixel(c)
  assert (w.pixel_to_world(x,y).separation(c).arcsec<1e-4).all()
  # JPEG uses north at top, pixel-center coords
  panels[k]=encode(path)
  for m,r in enumerate([a,b]):
   records.append(dict(host=hosts[a.aliases],candidate=name,event=r.event,plate=k,x=x[m],y=img.height-1-y[m],source=path.with_suffix('.jpg.url').read_text()))
 dt=b.PKMJD-a.PKMJD
 results.append(dict(host=hosts[a.aliases],candidate=name,early=a.event,late=b.event,obs_days=dt,rest_days=dt/(1+(a.zHEL+b.zHEL)/2),separation_arcsec=delta.arcsec,projected_kpc=delta.rad*.5*(a.d*1e6/(1+a.z)+b.d*1e6/(1+b.z)),delta_mu=b.mu-a.mu,dL_ratio=b.dL_mpc/a.dL_mpc))
 print(a.aliases,b.aliases,results[-1])
 panels['positions']=[[x1['x'],x1['y']] for x1 in records[-2:]]
 Path('assets/host'+str(a.event)).write_text(json.dumps(panels,separators=(',',':')))
q=pd.DataFrame(results);q.to_csv('records/sibling_tests.csv',index=False)
Path('assets/sibs').write_text(q.to_json(orient='records',double_precision=7))
pd.DataFrame(records).to_csv('records/host_plates.csv',index=False)
