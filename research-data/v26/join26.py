"""Join calibrated products to archive times. Pass the v25 inventory file."""
from pathlib import Path
from astropy.time import Time
from astropy.coordinates import SkyCoord
from scipy.stats import spearmanr
import json,sys,csv,hashlib,numpy as np
from get26 import digest
out=Path('out')
def load(k):return json.loads(Path(k+'.json').read_text())
cy,peg,ifu,redd=[load('out/'+x) for x in ['cygnus','peg','ifu','dustmap']]
def save(k,v):(out/k).write_text(json.dumps(v,separators=(',',':'),sort_keys=True,default=float,allow_nan=False))
def tab(k,rows):
 with (out/k).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(a for r in rows for a in r)),lineterminator='\n')
  w.writeheader();w.writerows(rows)
def isot(t):return Time(t,format='mjd').isot if t else None
stats=[r for r in cy['tests'] if r['tag']=='standard']
for i,r in enumerate(stats):r['ebv']=redd['values'][i]
stats2=[]
for tag,f in [('combined',lambda r:True),('east',lambda r:'3019_' in r['obs']),*[(f'dither{j}',lambda r,j=j:int(r['obs'].split('_')[1])==j) for j in (1,2,3)]]:
 q=[r for r in stats if f(r)]
 m=spearmanr([[r[k] for k in ('color','density','ebv')] for r in q]).statistic
 stats2.append(dict(tag=tag,n=len(q),colorDensity=m[0,1],dustColor=m[0,2],dustDensity=m[1,2]))
cy['groups']=stats2
meta={r['obs_id']:r for k in ('comet','prior','peg','hst','romca') for r in load(k)['data']}
products=[]
for key,d in [('Roman',cy),('Pegasus',peg),('IFU',ifu)]:
 for r in d.pop('products'):
  obs=r['id'].rsplit('_',1)[0];a=meta[obs]
  assert a['dataRights']=='PUBLIC',obs
  r.update(obs=obs,field=key,release=isot(a['t_obs_release']),archive=a['obsid'],ra=r.get('ra',a['s_ra']),dec=r.get('dec',a['s_dec']),read='SCI strip' if 'headerSHA' in r else 'file')
  if r['program']==8213:r['filter']='CH2-SHORT'
  products.append(r)
for k,name in [('@-170','JWST'),('500@399','Earth')]:
 r=ifu['geo'][k]
 products.append(dict(id='Horizons 90004938 '+name,field='Geometry',**{t:r[t] for t in ('url','sha256','bytes','ra','dec')},unit='AU',start='2026-11-05T18:16:51',read='ephemeris'))
products.append(dict(id='SFD IRSA E(B-V)',field='Dust',unit='mag',ra=314.577758,dec=43.798298,read='query FITS',**{t:redd[t] for t in ('url','sha256','bytes')}))
tab('products.csv',products)
tab('placements.csv',cy['tests'])
tab('apertures.csv',[r for rows in ifu['records'].values() for r in rows])
tab('cmd.csv',peg['pairs'])
tab('matches.csv',[dict(field=p['field'],**r) for p in cy['plates'] for r in p['marks']])
tab('depth.csv',peg['depth'])
old=json.load(open(sys.argv[1]))
prefixes={r[0].split('_wfi')[0] for r in old['recent']}
site={r[0] for r in old['sites']};jw={r[0] for r in old['webb']}
siteRows=load('offset')['results'];fresh=load('fresh')['results'];webb=load('recentjw')['data']
inv=dict(sites=[[a['fileSetName'],a['search_pos'],a['exposure_start_time'],a['filedate'],a['fileSetName'] in site] for a in siteRows],
 fresh=[[a['fileSetName'],a['exposure_start_time'],a['filedate'],a['fileSetName'].split('_wfi')[0] in prefixes] for a in fresh],
 webb=[[r[k] for k in ('obs_id','proposal_id','target_name','dataproduct_type','t_min','t_max','t_obs_release','dataRights')]+[r['obs_id'] in jw] for r in webb])
inv['hashes']={k:digest(Path(k+'.json')) for k in ('comet','prior','peg','hst','romca','cygnus','offset','recentro','fresh','recentjw')}
save('inventory26',inv)
a=SkyCoord(53.16531,-27.81413888888892,unit='deg').galactic
sky=[dict(name='Pablo’s Galaxy',idx=113,source='field26',ra=53.16531,dec=-27.81413888888892,l=a.l.deg,b=a.b.deg,pc=ifu['geo']['pc'],seconds=ifu['geo']['sec'],zone=6)]
save('evidence26',dict(peg=peg,cy=cy,ifu=ifu,products=products,sky=sky))
print('records',len(products),len(set(r.get('obs') for r in products if 'obs'in r)),sum(r['bytes'] for r in products),len(peg['pairs']),len(stats),stats2)
print('survey',[(k,len(inv[k]),sum(t[-1] for t in inv[k])) for k in ('sites','fresh','webb')])
print('webb public',sum(r[-2]=='PUBLIC' for r in inv['webb']),sum(r[-2]=='PUBLIC' and not r[-1] for r in inv['webb']))
