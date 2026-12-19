"""Assemble calibrated results, release fields, survey index and attribution."""
from pathlib import Path
import csv,json,sys,hashlib,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord
def read(p):return json.loads(Path(p).read_text())
def save(p,value):Path(p).write_text(json.dumps(value,default=float,separators=(',',':'),sort_keys=True,allow_nan=False))
def hashfile(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
old=read(sys.argv[1])
prev={r['id']:r for r in old['products']}
out=Path('out')
sites=read('sites.json')['results'];idx={r['fileSetName']:r for r in sites}
dates={r['obs_id']:r for p in sorted(Path().glob('public*.json'))for r in read(p)['data']}
jw={r['obs_id']:r for name in ['spec25.json','webb25.json']for r in read(name)['data']}
pulse,roman,sky,peg=[read(out/(name+'.json'))for name in ['pulse','roman','sky','peg']]
records=[]
for r in pulse['products']+roman['records']:
 k=r['id'].rsplit('_',1)[0];a=idx[k];d=dates.get(k,{});program=a['program']
 field={1089:'A',1084:'B',1097:'P',1098:'P'}[program]
 center={'A':(55.566163,-47.218395),'B':(264.343789,73.128312),'P':pulse['results']['position']}[field]
 rec=dict(id=r['id'],obs=k,field=field,program=program,instrument='Roman WFI',detector=a['detector'],band=a['optical_element'],ra=center[0],dec=center[1],start=r.get('start',a['exposure_start_time']),end=r.get('end',a['exposure_end_time']),created=r['created'],filedate=a['filedate'],release=Time(d['t_obs_release'],format='mjd').isot if d.get('t_obs_release') else None,context=a['crds_context'],pipeline=a['calibration_software_version'],exptime=a['effective_exposure_time'],sha256=r['sha256'],bytes=r['bytes'],url=r['url'],used24=r['id'] in prev,level='catalog' if r['id'].endswith('parquet') else 'detector')
 if rec['used24']:assert prev[r['id']]['sha256']==r['sha256']
 records.append(rec)
for r in sky['products']+peg['products']:
 k=r['id'].rsplit('_',1)[0];d=jw[k];prog=int(r['program'])
 field={5718:'Skyfire',16613:'SN',7196:'Pegasus',9294:'Polar',12786:'OBC',9425:'CAPERS'}[prog]
 rec={i:r[i] for i in ['id','start','end','created','context','pipeline','sha256','bytes','url']}
 rec.update(obs=k,field=field,program=prog,instrument='JWST '+k.split('_')[2].upper(),band=r['filter'],ra=r.get('ra',d['s_ra']),dec=r.get('dec',d['s_dec']),release=Time(d['t_obs_release'],format='mjd').isot,used24=r['id'] in prev,level='SCI byte range' if 'startByte'in r else ('catalog' if r['id'].endswith('ecsv') else 'x1d'))
 for key in ['startByte','stopByte','headerSHA','headerBytes','type','source']:
  if key in r:rec[key]=r[key]
 if prog==5718 and (not rec['ra'] or not rec['dec']):rec.update(ra=None,dec=None)
 records.append(rec)
records=sorted(records,key=lambda a:a['id'])
assert len(records)==204 and sum(r['used24']for r in records)==41
assert len(set(r['id'] for r in records))==len(records)
with (out/'products.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n');w.writeheader();w.writerows(records)
targets=[]
def add(key,name,ra,dec,pc,idx,zone,seconds=None):
 g=SkyCoord(ra,dec,unit='deg').galactic
 targets.append(dict(key=key,name=name,ra=ra,dec=dec,pc=pc,idx=idx,zone=zone,source='field25',l=g.l.deg,b=g.b.deg,seconds=seconds or pc*3.26156*31557600))
add('Peg','Pegasus W',peg['ra'],peg['dec'],peg['pc'],105,3)
for g in sky['galaxies']:add(str(g['key']),'Skyfire '+str(g['key']),g['ra'],g['dec'],g['pc'],106,6,g['lookback']*1e9*31557600)
obs=read('recent.json')['results']
prior=set(r['obs_id'] for r in old['webb'])
survey=dict(wfi18=len(obs),prefixMatches=len(set(i['fileSetName'].split('_wfi')[0]for i in obs)&set(i.split('_wfi')[0]for i in sys.argv[2:])),webb=len(jw),priorWebb=len(prior&set(jw)),sites=len(sites),dateMatches=len(dates))
# Compare the v24 WFI01 acquired subset by exposure prefix, without treating SCAs as new visits.
if len(sys.argv)==3:
 q=read(sys.argv[2])['file']
 survey['prefixMatches']=len(set(i['fileSetName'].split('_wfi')[0]for i in obs)&set(i[0].split('_wfi')[0]for i in q if i[-1]))
inventory=dict(sites=[[r['fileSetName'],r['program'],r['exposure_start_time'],r['filedate'],r['detector'],r['optical_element'],r['search_pos'],dates.get(r['fileSetName'],{}).get('t_obs_release')] for r in sites],recent=[[r['fileSetName'],r['exposure_start_time'],r['filedate']] for r in obs],webb=[[k,r['proposal_id'],r['target_name'],r['filters'],r['t_min'],r['t_max'],r['t_obs_release'],int(k in prior)] for k,r in sorted(jw.items())])
save(out/'inventory25',inventory)
p=pulse['results']
pairs=[]
for det,first,last in [('WFI05','22:22','23:16'),('WFI08','20:09','20:54')]:
 a=sorted([r for r in roman['records'] if r['field']=='P' and r['detector']==det and r['start'][11:16]>=first],key=lambda r:r['start'])
 assert len(a)==4
 tests=[]
 for method in ['native20','native30','native44','clean30']:
  v=[r[method] for r in a]
  tests.append(dict(method=method,flux=v,change=1-min(sum(v[:2]),sum(v[2:]))/max(sum(v[:2]),sum(v[2:])) if None not in v else None))
 pairs.append(dict(det=det,ids=[r['id'] for r in a],tests=tests))
p['pairs']=pairs
# Independent relative scale check between the two named positions.
sn=next(r for r in records if r['field']=='SN')
sep=SkyCoord(55.566163,-47.218395,unit='deg').separation(SkyCoord(sn['ra'],sn['dec'],unit='deg')).arcsec
summ=dict(archive=survey,sky=targets,roman=roman,pulse=p,peg=peg,lines=sky['galaxies'],rest=sky['rest'],joins=sky['joins'],other=sky['others'],sep=sep,products=records,queries={str(p):hashfile(p)for p in sorted(Path().glob('*.json')) if p.name in ['spec25.json','webb25.json','sites.json','recent.json'] or p.name.startswith('public')})
save(out/'evidence25',summ)
print(survey,sep,len(set(r['obs'] for r in records)))
for field in sorted(set(r['field'] for r in records)):
 a=[r for r in records if r['field']==field];print(field,len(a),sum(bool(r['release'])for r in a),min(r['start']for r in a),max(r['end']for r in a))
print(pairs)
