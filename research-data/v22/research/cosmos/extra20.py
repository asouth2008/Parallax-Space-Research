from scan20 import *
from skynodes import *
import asdf
def downloads(n):
 t=read(n+'roman');t=t[~t.fileSetName.str.contains('_p_')].copy()
 x,y=pts[n];t['dd']=np.hypot((t.ra-x)*np.cos(np.radians(y)),t.dec-y)*3600
 return t.sort_values('dd')
def get(t):
 sources13.V=V;sources13.fetch({k+'_cal.asdf':base+k+'_cal.asdf' for k in t.fileSetName})
if __name__=='__main__':
 t=downloads('sgrb');get(t[(t.optical_element=='F184')&t.fileSetName.str.startswith('r0105403')])
