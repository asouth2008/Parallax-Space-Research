from ray import *
from astropy.cosmology import Planck18
import base64
from astropy.coordinates import SkyCoord
exec(open('buildmap.py').read().split("a=read('cns')")[0])
a=pd.read_csv('records/deep.csv')
a=a[~a.name.str.startswith('A2744')]
a.to_csv('records/deep.csv',index=False)
G,im=json.load(open('assets/lensbase'))
items=[]
for k,(s,rows,b) in G.items():
 v=np.mean([[r['beta41x'],r['beta41y']] for r in rows],axis=0)
 ra,dec=w.all_pix2world([v/(abs(h['CDELT1'])*3600)+w.wcs.crpix-1],0)[0]
 items.append(['A2744 · source '+k,ra,dec,s['z']])
items.append(['A2744 · lens center',h['CRVAL1'],h['CRVAL2'],zL])
f=pd.DataFrame(items,columns='name ra dec z'.split())
f['d']=Planck18.comoving_distance(f.z.values).value/1000;f['time']=Planck18.lookback_time(f.z.values).value
write('deep',pd.concat([a.drop(columns=['l','b']),f],ignore_index=True))
def b64(p):return 'data:image/jpeg;base64,'+base64.b64encode(Path(p).read_bytes()).decode()
mass=pd.read_csv('lens/mass.csv')
data=[G,im,b64('lens/light.jpg'),mass[['radius_kpc','projected_total_Msun']].values.tolist()]
Path('assets/lens').write_text(json.dumps(data))
