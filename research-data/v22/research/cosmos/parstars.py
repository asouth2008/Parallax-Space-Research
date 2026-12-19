from pathlib import Path
import pandas as pd,numpy as np,json,base64
from astropy.coordinates import SkyCoord,Galactic
from astropy import units as u
from astropy.time import Time
from astropy.constants import c
from scipy.spatial import cKDTree
P=Path('assets')
def split(a,n=7):return json.loads(a.to_json(orient='split',index=False,double_precision=n))
def save(key,a):a.to_csv('records/'+key+'.csv',index=False)
def pack(key,data):Path('assets/'+key).write_text(json.dumps(data,allow_nan=False,separators=(',',':')))
a=pd.read_csv('records/near.csv')
raw=pd.read_csv('raw/cns.tsv',sep='\t',dtype=str,comment='#').iloc[2:]
raw['id']=pd.to_numeric(raw.CNS5,errors='coerce')
ids=raw.set_index('id').GaiaDR3.str.strip()
a['source_id']=a.id.map(ids).replace('',None)
g=pd.read_csv('par/gaiadr3.csv',dtype={'source_id':str}).set_index('source_id')
assert g.index.is_unique
a=a.join(g[['radial_velocity','radial_velocity_error','ruwe','phot_g_mean_mag','ra','dec']],on='source_id',rsuffix='_dr3')
a['offset_mas']=SkyCoord(a.ra,a.dec,unit='deg').separation(SkyCoord(a.ra_dr3,a.dec_dr3,unit='deg')).mas
a['accepted']=(a.radial_velocity_error<=3)&(a.ruwe<1.4)&(a.offset_mas<100)&(a.epoch==2016)&a.radial_velocity.notna()&a.pmRA.notna()&a.pmDec.notna()
a['filled']=a.accepted & a.rv.isna()
a['rv0']=a.rv.copy()
a.loc[a.filled,'rv']=a.loc[a.filled,'radial_velocity']
def basis(ra,dec):
 a,b=np.radians([ra,dec]);return np.array([[np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)],[-np.sin(a),np.cos(a),np.zeros_like(a)],[-np.cos(a)*np.sin(b),-np.sin(a)*np.sin(b),np.cos(b)]])
a['pm']=np.hypot(a.pmRA,a.pmDec)
a['tangential_kms']=4.74047046*a.pm*.001*a.d
a['light_yr']=a.d*u.pc.to(u.lyr)
a['light_shift_as']=a.pm*.001*a.light_yr
a['perspective_m_s_yr']=(a.tangential_kms**2)*1000*u.yr.to(u.s)/(a.d*u.pc.to(u.km))
v=SkyCoord(ra=a.ra.values*u.deg,dec=a.dec.values*u.deg,distance=a.d.values*u.pc,pm_ra_cosdec=a.pmRA.values*u.mas/u.yr,pm_dec=a.pmDec.values*u.mas/u.yr,radial_velocity=a.rv.values*u.km/u.s).galactic.velocity.d_xyz.value.T
a.loc[a.filled,['vx','vy','vz']]=v[a.filled]
assert (a.vx.notna()==a.rv.notna()).all()
a['approach_yr']=-a.d*a.rv/(a.rv**2+a.tangential_kms**2)/1.022712165e-6
a['min_pc']=a.d*a.tangential_kms/np.hypot(a.rv,a.tangential_kms)
a['rv_difference']=a.radial_velocity-a.rv0
a['rv_flag']=a.rv_difference.abs()>10
if __name__=='__main__':
 print('Gaia',len(g),'matches',a.radial_velocity.count(),'accepted',a.accepted.sum(),'added',a.filled.sum(),'all',a.vx.count(),'conflicts',a.rv_flag.sum())
 print(a.loc[a.pm>4200,['id','d','rv','rv0','radial_velocity','ruwe','approach_yr','min_pc','light_shift_as','perspective_m_s_yr']].round(3).to_string(index=False))
 print(a[a.filled].nsmallest(4,'min_pc')[['id','approach_yr','min_pc']])
 save('near_motion',a)
 cols=['name','ra','dec','d','mag','col','rv','pmRA','pmDec','epoch','vx','vy','vz','id','l','b','host','filled','radial_velocity_error','pm','tangential_kms','light_yr','light_shift_as','perspective_m_s_yr','rv_flag']
 b=a[cols].copy()
 b['id']=b.id.astype(str)
 links=json.load(open('par/nearlinks.json'))
 for i,k in enumerate(['host','assoc','plx4']):b[k]=[links.get(x,[None]*3)[i] for x in b.id]
 pack('near',split(b,8))
