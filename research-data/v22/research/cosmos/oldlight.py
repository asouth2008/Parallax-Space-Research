from newbands import *
from gaiaquery import tap
import fetchmotion as fm
from astroquery.mast import Observations
from astropy.coordinates import SkyCoord
import astropy.units as u
fm.root=P
def hst():
 s=Observations.query_criteria(coordinates=SkyCoord(150.076,2.214,unit='deg'),radius=90*u.arcsec,obs_collection='HST',filters='F814W',instrument_name='ACS/WFC',calib_level=3)
 print(len(s),flush=True);s.write(P/'old.ecsv',overwrite=True)
def crossid():
 d={'dr4.csv':(P/'gcos.csv.url').read_text().replace('gaiadr3','gaiadr4')}
 for label,x,y in [(221,150.06180,2.213634),(111,150.092644,2.215499)]:
  d['sim%d.csv'%label]=tap("select main_id,otype,ra,dec,pmra,pmdec from basic where 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%s,%s,0.0015))"%(x,y),'https://simbad.cds.unistra.fr/simbad/sim-tap/sync')
  d['viz%d.tsv'%label]='https://vizier.cds.unistra.fr/viz-bin/asu-tsv?-c='+str(x)+'%20%2B'+str(y)+'&-c.rs=2.5&-out.max=4&-out.add=_r&-sort=_r'
 fm.run(d)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as e:list(e.map(lambda x:x(),[hst,crossid]))
