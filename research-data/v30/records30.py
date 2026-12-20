"""Public record ledger, repeated MIRI field and prior clock coverage."""
from gas30 import *
from astropy.time import Time
from astropy.coordinates import SkyCoord
from astropy import units as U
def utc(m):return Time(float(m),format='mjd').isot
def prior():return Path(sys.argv[1])
def ledger():
 rows=[]
 def add(d):
  rows.append({k:d.get(k,'') for k in 'tag id ra dec start end created filedate release context version unit sha256 bytes head headerBytes byte0 byte1 conv url'.split()})
 for p in sorted(R.glob('[ma]???.npz')):
  add(json.loads(str(np.load(p)['meta'])))
 ix={q['obs_id']:q for q in [*csv.DictReader(open(prior()/'webb.csv')),*json.load(open(R/'m51.json'))['data'],*json.load(open(R/'hst.json'))['data']]}
 for p in sorted(R.glob('*.meta')):
  d=json.loads(p.read_text());r=ix[d['id'].replace('_drz.fits','').replace('_i2d.fits','')]
  assert r['dataRights'].upper()=='PUBLIC'
  if p.name.startswith('hst'):
   d.update(tag='l'+r['filters'],ra=202.918,dec=36.46999,url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/'+d['id'],start=utc(r['t_min']),end=utc(r['t_max']))
  else:d.update(tag=('w' if p.name.startswith('jw0') and p.name[3] in '13' else 'r'+p.name[10:12])+p.stem.split('f')[-1])
  add(dict(d,release=utc(r['t_obs_release']),bytes=d['byte1']-d['byte0']))
 for n,url,*_ in jobs():
  if n not in ['co.fits.gz','readme.txt','trick.pdf','padave.pdf']:continue
  a=n.startswith('co.')
  add(dict(id=url.split('/')[-1],url=url,tag='co' if a else n.split('.')[0],unit='K km/s' if a else '',created='2011-03-16' if a else '',release='2013-04-08' if a else '',sha256=sha(R/n),bytes=(R/n).stat().st_size))
 table('products.csv',rows)
 clock=json.load(open(R/'clock.json'))['results'];a=sorted([q for q in clock if q['detector'] and q['optical_element']=='F129'],key=lambda v:v['exposure_start_time'])
 b={q['id'] for t in ['train','control29'] for q in json.load(open(prior()/(t+'.json')))}
 print(len(clock),len(a),a[-1]['exposure_end_time'],set(q['fileSetName'] for q in a)-b)
 table('coverage.csv',[{k:v[k] for k in 'fileSetName detector exposure_start_time exposure_end_time filedate crds_context'.split()}|dict(in29=int(v['fileSetName'] in b)) for v in clock if v['detector']])
def other():
 a={p.stem:np.load(p) for p in R.glob('a???.npz')}
 save(pic([np.where(a[k]['mask']==0,a[k]['z'],np.nan)[270:1231,270:1231]for k in ('a184','a087','a062')],360),'south')
 b={p.name[10:12]+p.stem.split('f')[-1]:webb(p,.07,340) for p in R.glob('jw08*.meta')}
 print(list(b))
 save(pic([b[k] for k in ['49444w','49444w','49200w']],440),'ribbons')
 rows=[]
 for tag in ['02','04']:
  save(pic([b[tag+k] for k in ['1500w','1280w','560w']],380),'rim'+tag)
 for k in ['560w','1280w','1500w']:
  # grid of disjoint 1.4 arcsec box medians. Common valid support at all four control shifts.
  def bins(tag):return np.median(b[tag+k][:680,:680].reshape(34,20,34,20),axis=(1,3))
  x=bins('02')[2:-2,2:-2];y=bins('04')
  A=np.array([np.roll(y,(i,j),axis=(0,1))[2:-2,2:-2] for i,j in [(0,0),(2,0),(-2,0),(0,2),(0,-2)]])
  m=np.isfinite(x+A).all(axis=0)
  rho=[spearmanr(x[m],z[m]).statistic.round(5) for z in A]
  rows.append(dict(band=k,n=m.sum(),aligned=rho[0],north=rho[1],south=rho[2],east=rho[3],west=rho[4]))
 print(rows);table('repeat.csv',rows)
def main():
 l=json.loads((O/'lens.json').read_text());sky=[]
 for i,k in enumerate(['lens','source']):
  u=SkyCoord(202.918,36.46999,unit='deg').galactic;look,d=l['epochs'][0][k]
  sky.append(dict(name=['J1331','J1331 background'][i],zone=5,ra=202.918,dec=36.46999,seconds=look*31557600e9,pc=d*1e6,source='lens30',idx=i,l=u.l.deg,b=u.b.deg))
 def read(n):return [{k:(v if k in ['image','run','band'] else float(v))for k,v in r.items()} for r in csv.DictReader((O/n).open())]
 dump('evidence30',dict(sky=sky,gas=json.loads((O/'gas.json').read_text()),fold=read('sectors.csv'),lens=l,slit=read('slit.csv'),points=read('apertures.csv')[:4],repeat=read('repeat.csv')))
if __name__=='__main__':
 ledger();other();main()
