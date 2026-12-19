"""Pin the returned inventory and measurements. The release build reads these snapshots."""
import json,hashlib,sys,os,numpy as np,pyarrow.parquet as pq
from pathlib import Path
from astropy.time import Time
from astropy.coordinates import SkyCoord
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.load(open(p))
def utc(t):return Time(t,format='mjd').isot if t else None
def dump(p,v):Path(p).write_text(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False,default=float))
old=read(sys.argv[1]); grids=read('out/grid.json'); warm=read('out/warm.json')
files,obs,points,gc=[read(n+'.json')['results'] for n in ['file','obs','points','gc']]
byid={r['fileSetName']:r for r in points+files}
caom={r['obs_id']:r for r in read('rc.json')['data']}
web={r['obs_id']:r for r in read('webb.json')['data']}
dates={r['obs_id']:r for r in read('date24.json')['data']}
assert len(caom)==9536 and len(web)==45
for k,v in dates.items():
 if k in caom:assert abs(v['t_obs_release']-caom[k]['t_obs_release'])<0.00001
prior=Path(__file__).with_name('v23sample.txt').read_text().splitlines()
ids=lambda rows:set(i['fileSetName'] for i in rows)
assert len(prior)==500 and ids(obs)<=ids(files)
assert ids(old['brick'])==ids(gc)
for a in gc:
 b=next(r for r in old['brick'] if r['fileSetName']==a['fileSetName'])
 assert b['s_region']==a['s_region']
 a['marginArcsec']=b['marginArcsec']
survey=[]
for prog in sorted(set(i['program'] for i in files)):
 a=[i for i in files if i['program']==prog]
 survey.append(dict(program=prog,title=a[0]['program_title'],n=len(a),new=len(ids(a)&ids(obs)),overlap=len(ids(a)&set(prior)),release=len(ids(a)&set(caom)),first=min(i['exposure_start_time'] for i in a),last=max(i['exposure_end_time'] for i in a),bands=sorted(set(i['optical_element'] for i in a))))
obsledger=[]
for r in sorted(files,key=lambda x:x['fileSetName']):
 k=r['fileSetName'];obsledger.append([k,r['program'],r['exposure_start_time'],r['exposure_end_time'],r['filedate'],r['ra'],r['dec'],r['optical_element'],int(k in prior),int(k in ids(obs))])
cols=['obs_id','proposal_id','filters','t_min','t_max','t_obs_release','s_ra','s_dec','t_exptime']
dump('out/inventory24',dict(roman=[[caom[k][col] for col in cols] for k in sorted(caom)],file=obsledger))
prod=[]
for p in sorted(Path('raw').iterdir()):
 k=p.name.rsplit('_',1)[0];image=next((r for r in list(grids.values())+warm if r['id']==p.name),None)
 w=k in web
 rec=dict(id=p.name,obs_id=k,instrument='JWST MIRI' if w else 'Roman WFI',sha256=digest(p),bytes=p.stat().st_size)
 if w:
  a=web[k];rec.update(program=int(a['proposal_id']),band=a['filters'],pipeline=image['pipeline'],context=image['context'],release=utc(a['t_obs_release']),field=image['field'],ra=image['center'][0],dec=image['center'][1],target=a['target_name'],url='https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name='+p.name,exposure=a['t_exptime'])
 else:
  a=byid[k];rec.update(program=a['program'],band=a['optical_element'],pipeline=a['calibration_software_version'],context=a['crds_context'],release=utc(caom.get(k,dates.get(k,{})).get('t_obs_release')),field=(image or {}).get('field',{1009:'Standard',1098:'Pulse',1400:'Wide'}.get(a['program'])),ra=a['ra'],dec=a['dec'],filedate=a['filedate'],detector=a['detector'],footprint=a['s_region'],url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+p.name,exposure=a['effective_exposure_time'])
 if image:rec.update(start=image['start'],end=image['end'],created=image['created'])
 else:
  md=pq.ParquetFile(p).metadata.metadata
  rec.update(start=a['exposure_start_time'],end=a['exposure_end_time'],created=md[b'roman.meta.file_date'].decode(),parentCreated=md[b'roman.meta.image.file_date'].decode())
 prod.append(rec)
Path('out/PRODUCTS.sha256').write_text(''.join(i['sha256']+'  '+i['id']+'\n' for i in prod))
series=read('out/series.json');im=read('out/images.json')
sky=[]
for k,idx,name,zone,pc in [('Bridge',94,'NGC 5195',4,8580000),('Pair',95,'Antennae midpoint',4,22000000),('Core',96,'R136 field',3,49590),('Polar',98,'J0146+4914',1,im['Polar']['pc']),('Spiral',99,'M74 parallel',4,9840000)]:
 ra,dec=grids[im[k]['keys'][0]]['center'];g=SkyCoord(ra,dec,unit='deg').galactic
 sky.append(dict(name=name,ra=ra,dec=dec,zone=zone,pc=pc,seconds=pc*3.26156*31557600,l=g.l.deg,b=g.b.deg,idx=idx,source='field24'))
snapshot={n:digest(n) for n in ['obs.json','file.json','gc.json','points.json','rc.json','date24.json','webb.json','gaia24.csv','gaiaB.csv']}
out=dict(registration=read('out/registration.json'),series=series,images=im,grids=grids,warm=warm,products=prod,sky=sky,survey=survey,brick=gc,webb=[dict(**r,previous=k in set(i['obs_id'] for i in old['window'])) for k,r in sorted(web.items())],checks=snapshot,standard23={k:old['images']['F210Msub640'][k] for k in ('id','start','rows')},archive=dict(first=utc(min(i['t_obs_release'] for i in caom.values())),last=utc(max(i['t_obs_release'] for i in caom.values())),exposureKeys=len(set(i.split('_wfi')[0] for i in caom)),count=len(caom),countGC=sum(bool(r['detector']) for r in gc),overlap=len(ids(files)&set(prior)),acquired=len(obs)))
dump('out/evidence24',out)
print(out['archive'],len(prod),sum(bool(r['release']) for r in prod),len(set(r['obs_id'] for r in prod)))
print([(s['program'],s['n'],s['new'],s['release']) for s in survey])
print([(r['id'],r['release']) for r in prod if r['release'] and r['id'].endswith('.asdf')])
