"""Package reproducible measurements and record public observations, access and processing separately."""
from echo31 import *
from fetch31 import sha
def records():
 def read(n):return json.load(open(R/(n+'.json')))
 ids={i['obs_id']:i for t in ['webb','m51','north','ribbon']+[p.stem for p in R.glob('uds?.json')] for i in read(t)['data']}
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
 for p in sorted(R.glob('*.npz')):
  with np.load(p)as q:
   if 'meta'in q:record(json.loads(str(q['meta'])))
 record(dict(id='paws-pdbi+30m-12co10-1as-mom0.fits.gz',sha256=sha(R/'co.fits.gz'),unit='K km/s',url='https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/paws-pdbi+30m-12co10-1as-mom0.fits.gz'))
 table('products.csv',rows)
 summary={}
 for n in ['uds','uds0','webb','roman','clock','loc','ribbon','north','m51','clockwebb']:
  a=read(n);r=a.get('data',a.get('results',[]));summary[n]=dict(records=len(r),sha256=sha(R/(n+'.json')))
 dump('inventory31',summary)
 data={k:json.load(open(O/(k+'.json')))for k in ['deep','phase','transient','material','marker','light','frozen']}
 sky=[]
 for i,(name,q,D)in enumerate([('Cas A',sn,3400),('Echo sheet',loc,data['light']['z'][0])]):
  sky.append(dict(name=name,zone=2,ra=q.ra.deg,dec=q.dec.deg,seconds=D*102927125,pc=D,source='light31',idx=i,l=q.galactic.l.deg,b=q.galactic.b.deg))
 data.update(sky=sky);dump('evidence31',data)
 print(len(rows),'products',sky)
if __name__=='__main__':records()
