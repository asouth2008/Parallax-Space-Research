"""Freeze inputs, measurements and clocks for the viewer. Run after all measurement scripts."""
import csv,json,sys,hashlib,os
from pathlib import Path
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord
from more27 import urls
from gaia27 import gaia,tap
from star27 import q
from tess27 import url as tessurl,ids
import numpy as np
out=Path('out');root=Path(sys.argv[1]);products=[]
def load(n):return json.loads(Path(n).read_bytes())
def write(n,obj):(out/n).write_text(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False,default=float))
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def table(name):return list(csv.DictReader(open(out/(name+'.csv'))))
def dump(n,rows):
 with open(out/n,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
  w.writeheader();w.writerows(rows)
t=load('tess.json')['data'];j=load('mast.json')['data']
a,b=[load(root/f'v{i}/inventory{i}') for i in [25,26]]
used={v[0] for v in a['webb']+b['webb']}
sites={v[0] for v in a['sites']}
fresh={v[0].split('_wfi')[0] for v in b['fresh']}
cols=['obs_id','proposal_id','target_name','filters','t_min','t_max','t_obs_release','dataRights']
inv=dict(webb=[[r[k] for k in cols]+[r['obs_id'] in used] for r in j],fresh=[[r['fileSetName'],r['exposure_start_time'],r['filedate'],r['fileSetName'].split('_wfi')[0] in fresh] for r in load('newcam.json')['results']],sites=[[r['fileSetName'],r['search_pos'],r['exposure_start_time'],r['filedate'],r['fileSetName'] in sites] for r in load('fieldcheck.json')['results']])
foot={r['fileSetName']:r['s_region'] for r in load('foot.json')['results']}
inv.update(foot=foot,hashes={p:sha(p+'.json') for p in ['fieldcheck','foot','mast','newcam','tess']})
write('inventory27',inv)
for k in ['webb','sites','fresh']:print(k,len(inv[k]),sum(int(v[-1]) for v in inv[k]))
print('webb public',sum(r[7]=='PUBLIC' for r in inv['webb']),sum(r[7]=='PUBLIC' and not r[-1] for r in inv['webb']))
for r in csv.DictReader(open(root/'v26/products.csv')):
 if r['id'].endswith('parquet') or (r['program']=='7119' and r['filter'] in ['F090W','F150W']):
  products.append({k:v for k,v in r.items() if v})
  if r['id'].endswith('parquet'):assert r['obs'] in foot
assert len(products)==38
def utc(m):return Time(m,format='mjd').isot
for name,u in list(urls())+[(i+'_lc.fits',tessurl(i)) for i in ids()]+[(Path(k).name,v) for k,v in gaia()]+[('ato.csv',tap(q))]:
 p=Path('raw')/name
 r=dict(id=name,url=u,sha256=sha(p),bytes=p.stat().st_size,read='file')
 if name.endswith('.fits'):
  h=fits.getheader(p);obs=name.rsplit('_',1)[0]
  v=next(v for v in j+t if v['obs_id']==obs)
  assert v['dataRights']=='PUBLIC'
  field='TESS' if name.startswith('tess') else 'MIRI' if v['proposal_id']=='9294' else 'IFU'
  r.update(field=field,program=v['proposal_id'],obs=obs,archive=v['obsid'],filter=v['filters'],start=h.get('DATE-BEG',h.get('DATE-OBS')),end=h['DATE-END'],created=h['DATE'],release=utc(v['t_obs_release']),pipeline=h.get('CAL_VER',h.get('PROCVER')),context=h.get('CRDS_CTX',''),ra=v['s_ra'],dec=v['s_dec'],unit='e-/s' if field=='TESS' else 'MJy/sr',exp=v['t_exptime'],detector=v['instrument_name'])
 else:r.update(field='TESS' if name=='exo.csv' else 'MIRI' if name=='ato.csv' else 'Roman',read='table response',program='Gaia + XP / distances' if name.endswith('40.csv') else 'Gaia + distances' if name=='ato.csv' else 'Kuhn et al.' if name in ('t2','t7') else 'NASA Exoplanet Archive' if name=='exo.csv' else 'IPHAS')
 products.append(r)
dump('products.csv',products)
d={name:load(out/(name+'.json')) for name in ['cyg','clock','line','injection','miri']}
d.update(products=products,sky=[])
for k,ra,dec,pc,idx,zone in [('ATO J026.6489+49.2452',d['miri']['ra'],d['miri']['dec'],d['miri']['d'],117,1),('TN J0121+1320',d['line']['ra'],d['line']['dec'],d['line']['pc'],119,6)]:
 c=SkyCoord(ra,dec,unit='deg').galactic
 d['sky'].append(dict(name=k,ra=ra,dec=dec,pc=pc,seconds=pc*1.02927125e8 if idx==117 else d['line']['seconds'],idx=idx,zone=zone,source='field27',l=c.l.deg,b=c.b.deg))
for key,s in d['cyg'].items():
 s['stars']=[[r['source']]+[float(r[k]) for k in 'ra dec pc lo hi ext err g young'.split()]+[int(r['image_flags'] or -1),r['first'],r['raw213']] for r in table('stars') if r['field']==key]
 s['positions']=[[float(r['x']),float(r['y'])] for r in table('registered') if r['field']==key]
dump('recovery.csv',[dict(color=c,ab=m,threshold=k,region=j,n=v[0],short=v[1],long=v[2],both=v[3]) for c,m,k,*u in d['injection']['rows'] for j,v in zip(['inner','outer'],u)])
dump('photometry.csv',[dict(wave=z['wave'],dx=z['dx'],dy=z['dy'],matched=z['matched'],**a) for z in d['miri']['bands'] for a in z['tests']])
dump('windows.csv',[dict(zip('series aperture z halfWidth micron excess noise controls higher median'.split(),r)) for r in d['line']['rows']])
dump('cells.csv',[dict(field=k,**dict(zip('cell east north samples n color'.split(),r))) for k,z in d['cyg'].items() for r in z['cells']])
dump('slices.csv',[dict(field=k,**r) for k,z in d['cyg'].items() for r in z['slices']])
dump('pairing.csv',[dict(field=k,**r) for k,z in d['cyg'].items() for r in z['pairs']])
write('evidence27',d)
print('sources',len(products),'sky',d['sky'])
