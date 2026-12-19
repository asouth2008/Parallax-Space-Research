from scan18 import *
from fetch16 import mast,base
from skynodes import *
import chunks16 as ch
V=Path('vault19');V.mkdir(exist_ok=True);sources13.V=V;ch.V=V
def url(k):return mast+'mast:JWST/product/'+k+'_i2d.fits'
ch.url=url
def jw(n):
 d=read(n+'JWST')
 return d[(d.calib_level==3)&(d.dataRights=='PUBLIC')&d.instrument_name.str.contains('NIRCAM/IMAGE|MIRI/IMAGE')].sort_values('t_min')
def rom(n):
 t=read(n+'roman');x,y=pts[n];t['offset']=np.hypot((t.ra-x)*np.cos(np.radians(y)),t.dec-y)*3600
 return t[(t.program==1054)&~(t.fileSetName.str.contains('_p_'))].sort_values('offset')
if __name__=='__main__':
 for n in ['sgr','sgrb']:
  print(jw(n)[['obs_id','t_min']].to_string(index=False));print(rom(n).groupby('optical_element').head(2)[['fileSetName','exposure_start_time','offset']].to_string(index=False))
