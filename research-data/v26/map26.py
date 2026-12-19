"""IRSA public SFD query. Resolve the temporary URL at runtime only."""
import xml.etree.ElementTree as E
from get26 import *
from scipy.stats import spearmanr
from scipy.ndimage import map_coordinates
url="https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?locstr=314.577758+43.798298+equ+j2000"
if __name__=='__main__':
 p=Path('first.xml');get(url,p)
 u=E.parse(p).find('.//image').text.strip()
 assert u.startswith('https://irsa.ipac.caltech.edu') and u.endswith('Dust.fits')
 f=Path('raw','sfd.fits');get(u,f)
 h=fits.open(f)[0];print(h.header.tostring(sep='\n')[:1450]);print(h.data.shape)
 a=json.load(open('out/cygnus.json'))
 pts=[r for r in a['tests'] if r['tag']=='standard']
 w=WCS(h.header)
 x,y=w.world_to_pixel_values(*np.array([[r['ra'],r['dec']] for r in pts]).T)
 v=map_coordinates(h.data,[y,x],order=1,cval=np.nan)
 print(v)
 assert np.isfinite(v).all()
 res=dict(url=url,sha256=digest(f),bytes=f.stat().st_size,values=list(v.astype(float)),color=spearmanr(v,[r['color'] for r in pts]).statistic,density=spearmanr(v,[r['density'] for r in pts]).statistic)
 print(res)
 Path('out/dustmap.json').write_text(json.dumps(res))
