"""Snapshot, asset hashes and shared endpoints. UTC. Run after measurement scripts."""
from rays32 import *
from fetch32 import sha
from spectra32 import base
import re
def records():
 def read(n):return json.load(open(R/(n+'.json')))
 ids={i['obs_id']:i for t in ['webb','echo','maki','luna','uds','tri'] for i in read(t)['data']}
 rows=[]
 def record(m):
  rows.append({k:m.get(k,'')for k in 'id target ra dec start end created filedate release context version unit scale head headerBytes sci wht extension0 extension1 extension2 sha256 bytes conv xy url'.split()})
 for p in sorted(R.glob('jw*.meta')):
  d=json.loads(p.read_text());a=ids.get(p.stem)
  if a:
   assert a['dataRights']=='PUBLIC'
   d.update(target=a['target_name'],release=Time(a['t_obs_release'],format='mjd').isot)
  else:print('CAOM missing',p.stem)
  for tag in ['sci','wht']:
   if tag in d:assert sha(p.with_suffix('.'+tag))==d[tag][-1]
  record(d)
 for p in sorted(R.glob('r01*.npz')):
  with np.load(p)as q:
   if 'meta'in q:record(json.loads(str(q['meta'])))
 for p in sorted(R.glob('uds-*.fits')):
  h=fits.getheader(p)
  record(dict(id=p.name,target='3D-HST GO 12328',start=Time(h['EXPSTART'],format='mjd').isot,end=Time(h['EXPEND'],format='mjd').isot,unit=h['BUNIT'],ra=34.3997,dec=-5.195,url=base+'UDS_WFC3_V4.1.5/'+p.name[:6]+'/'+p.name,sha256=sha(p),bytes=p.stat().st_size))
 for row in csv.DictReader(open(O/'checksouth.csv')):record(row)
 for n,url in [('gcat.tar.gz',base+'uds_3dhst_v4.1.5_catalogs.tar.gz'),('grism.tsv','https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/225/27'),('vis8527','https://www.stsci.edu/jwst-program-info/visits/?program=8527'),('dja44.json','https://s3.amazonaws.com/msaexp-nirspec/extractions/nirspec_public_v4.4.json'),('paws-cube.gz','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/paws-pdbi+30m-12co10-1as-cube.fits.gz')]:
  p=R/n;record(dict(id=n if n!='paws-cube.gz' else url.split('/')[-1],unit='K' if n.startswith('paws')else '',sha256=sha(p),bytes=p.stat().st_size,url=url,created='2011-07-19T00:00:00'if n.startswith('paws') else ''))
 table('products.csv',rows)
 summary={}
 for n in ['uds','webb','roman','clock','loc','echo','maki','luna','m51','tri','public32']:
  a=read(n);r=a.get('data',a.get('results',[]));summary[n]=dict(records=len(r),sha256=sha(R/(n+'.json')))
 dump('inventory32',summary)
 subset=sorted((r for r in ids.values() if r['proposal_id']=='8527'and '-f444w' in r['obs_id']),key=lambda r:r['t_min'])
 table('status.csv',[dict(id=r['obs_id'],start=Time(r['t_min'],format='mjd').isot,end=Time(r['t_max'],format='mjd').isot,release=Time(r['t_obs_release'],format='mjd').isot,rights=r['dataRights'],used=int(any(t['id']==r['obs_id']+'_i2d.fits'for t in rows))) for r in subset])
 table('sweep.csv',[dict(id=r['obs_id'],target=r['target_name'],band=r['filters'],start=Time(r['t_min'],format='mjd').isot,end=Time(r['t_max'],format='mjd').isot,release=Time(r['t_obs_release'],format='mjd').isot,rights=r['dataRights']) for r in read('webb')['data']])
 data={k:json.load(open(O/(k+'.json')))for k in ['flow','depth','shell','rays','plates','south','strict']}
 sky=[]
 def add(name,zone,ra,dec,D,sec,source,idx):
  q=SkyCoord(ra,dec,unit='deg')
  sky.append(dict(name=name,zone=zone,ra=ra,dec=dec,seconds=sec,pc=D,source=source,idx=idx,l=q.galactic.l.deg,b=q.galactic.b.deg))
 for i,q in enumerate(data['depth']['rows']):add('UDS '+q['tag'],5,q['ra'],q['dec'],q['base'][1][1]*1e6,q['base'][0][1]*31557600e9,'counterparts32',i)
 a=data['shell'];add('M33 rim',3,a['ra'],a['dec'],809000,809000*102927125,'shell32',0)
 for i,q in enumerate(data['rays'][8::2]):add(q['name'],2,q['ra'],q['dec'],q['geom'][2],q['geom'][2]*102927125,'rays32',i+4)
 data.update(sky=sky);dump('evidence32',data)
 print(len(rows),'products',len(sky),'positions')
 grid({p.stem[2:7]+p.stem[-5:]:sw(p,n=280)[0]for p in sorted(R.glob('jw0[78]*miri*.meta')) if 'wht'in json.load(open(p))},'side.jpg',216,3)
if __name__=='__main__':records()
