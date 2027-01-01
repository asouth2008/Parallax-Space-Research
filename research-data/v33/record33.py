"""Source handles and query receipts, UTC cut 2027-01-01 00:33."""
from rays33 import *
from images33 import read,sha
def main():
 ids={r['obs_id']:r for r in read('webb')+read('hst')}
 rows=[]
 def record(m):rows.append({k:m.get(k,'')for k in 'id target ra dec start end created filedate release context version unit scale head headerBytes sci wht extension0 extension1 extension2 sha256 bytes conv xy url'.split()})
 for p in sorted(R.glob('jw*.meta')):
  d=json.loads(p.read_text());a=ids[p.stem];assert a['dataRights']=='PUBLIC'
  d.update(target=a['target_name'],release=Time(a['t_obs_release'],format='mjd').isot)
  for tag in ['sci','wht']:assert sha(p.with_suffix('.'+tag))==d[tag][-1]
  record(d)
 for p in sorted([*R.glob('r01*.npz'),*R.glob('tile*.npz')]):
  with np.load(p)as q:record(json.loads(str(q['meta'])))
 for p in sorted(R.glob('*.fits')):
  if p.name.startswith(('m33-6','m33-20','match_','sii_minus')):continue
  h=fits.getheader(p);d=dict(id=p.name,target='M33',unit=h.get('BUNIT',''),start=h.get('DATE-OBS',''),end=h.get('DATE-END',''),created=h.get('DATE',''),ra=h.get('CRVAL1',''),dec=h.get('CRVAL2',''),url='https://sundog.stsci.edu/m33/images/'+p.name)
  if p.name.startswith('hst'):
   a=ids[p.name[:-9]]
   d.update(ra=a['s_ra'],dec=a['s_dec'],start=Time(h['EXPSTART'],format='mjd').isot,end=Time(h['EXPEND'],format='mjd').isot,unit=fits.getheader(p,1)['BUNIT'],release=Time(a['t_obs_release'],format='mjd').isot,url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/'+p.name)
  record(dict(**d,bytes=p.stat().st_size,sha256=sha(p)))
 for name,url in [('paws-cube.gz','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/paws-pdbi+30m-12co10-1as-cube.fits.gz'),('psj1','https://arxiv.org/pdf/1911.12123'),('psj2','https://arxiv.org/pdf/2309.04285'),('psj4','https://arxiv.org/pdf/2206.09266'),('chandra','https://arxiv.org/pdf/1002.1839')]:
  p=R/name;record(dict(id=url.split('/')[-1],unit='K' if name=='paws-cube.gz'else'',url=url,bytes=p.stat().st_size,sha256=sha(p)))
 table('products.csv',rows)
 inv={}
 for k in 'webb taken roman newfiles clock sites cas hst tri spiral psHST psJWST a370HST a370JWST'.split():
  p=R/(k+'.json')
  if p.exists():inv[k]=dict(records=len(read(k)),sha256=sha(p))
 dump('inventory33',inv)
 old={r['id']:r['rights'] for r in csv.DictReader(open(B/'v32/sweep.csv'))}
 table('release.csv',[dict(id=r['obs_id'],target=r['target_name'],band=r['filters'],start=Time(r['t_min'],format='mjd').isot,end=Time(r['t_max'],format='mjd').isot,release=Time(r['t_obs_release'],format='mjd').isot,rights=r['dataRights'],prior=old.get(r['obs_id'],'absent')) for r in read('webb')])
 table('status.csv',[dict(id=r['obs_id'],start=Time(r['t_min'],format='mjd').isot,end=Time(r['t_max'],format='mjd').isot,release=Time(r['t_obs_release'],format='mjd').isot,rights=r['dataRights']) for r in read('cas')if '051'in r['obs_id']])
 ids=sorted(r['fileSetName'] for r in read('clock')if r['optical_element']=='F129')
 table('f129.csv',[dict(id=k)for k in ids])
 data={k:json.load(open(O/(k+'.json')))for k in ['quad','dragon','rim','session','cal']}
 sky=[]
 def add(name,ra,dec,z,source,idx):
  q=SkyCoord(ra,dec,unit='deg')
  sky.append(dict(name=name,zone=5,ra=ra,dec=dec,seconds=cosmo.lookback_time(z).value*31557600e9,pc=cosmo.comoving_distance(z).value*1e6,source=source,idx=idx,l=q.galactic.l.deg,b=q.galactic.b.deg))
 for name,z,i in [('PS J0147 G',.678,4),('PS J0147 A',2.357,0)]:
  a=data['quad']['rows'][i];add(name,a['RA'],a['Dec'],z,'sight33',i)
 d=data['dragon']['rows'][0];add('Dragon arc',d['ra'],d['dec'],.725,'peaks33',0)
 data['stress']=[{k:float(v)if k not in ('field','name')else v for k,v in row.items()}for row in csv.DictReader(open(O/'stress.csv'))]
 data.update(sky=sky);dump('evidence33',data)
 print(len(rows),'products',len(sky),'positions')
if __name__=='__main__':main()
