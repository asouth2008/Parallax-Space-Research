"""Independent Roman catalog tests. Run from the directory containing raw/."""
import glob,os,json,numpy as np,pyarrow.parquet as pq,csv,gzip
from scipy.spatial import cKDTree
from astropy.time import Time
from pathlib import Path
import sys,hashlib
fil={r['fileSetName']:r for r in json.load(open('sites.json'))['results']}
os.makedirs('out',exist_ok=True)
def load(prefix):
 for p in sorted((glob.glob('raw/'+prefix+'*parquet') if prefix!='r01098' else glob.glob(str(Path(sys.argv[1])/'r01098*parquet')))):
  a=pq.read_table(p,columns='ra dec x_psf y_psf aper02_flux aper04_flux psf_flux psf_flux_err image_flags image_flags2 warning_flags psf_flags is_extended nn_distance label'.split())
  t={k:a[k].to_numpy() for k in a.column_names}
  mask=np.isfinite(t['ra']+t['dec']+t['psf_flux']+t['psf_flux_err'])&(t['psf_flux']>0)&(t['psf_flux_err']>0)
  b={k:v[mask] for k,v in t.items()}
  b['ok']=(b['psf_flags']==0)&(b['warning_flags']==0)&((b['image_flags']&3)==0)&(b['image_flags2']==0)&~b['is_extended']
  yield Path(p).name.split('_cat')[0],b
def xy(a,cos):return np.c_[a['ra']*cos,a['dec']]*3600
def match(ref,b):
 cos=np.cos(np.deg2rad(np.median(ref['dec'])))
 u,v=xy(ref,cos),xy(b,cos)
 d,i=cKDTree(v).query(u)
 ok=(d<.09)&(cKDTree(u).query(v)[1][i]==np.arange(len(d)))&b['ok'][i]
 return i,ok,d
def mad(a,axis=0):return 1.4826*np.nanmedian(abs(a-np.nanmedian(a,axis=axis,keepdims=True)),axis=axis)
def series(prefix):
 items=list(load(prefix));base=items[0][1];R=[];E=[];Q=[];D=[];meta=[]
 for key,b in items:
  i,ok,d=match(base,b)
  f=np.where(ok,b['psf_flux'][i],np.nan)
  R.append(f);E.append(b['psf_flux_err'][i]);Q.append(b['image_flags'][i]);D.append(d)
  r=fil[key];meta.append(dict(id=key,start=r['exposure_start_time'],end=r['exposure_end_time'],matches=int(ok.sum()),offset95=np.percentile(d[ok],95) if ok.any() else None,rows=len(b['ok']),eligible=int(b['ok'].sum()),ra=r['ra'],dec=r['dec']))
 R,E,Q,D=map(np.array,(R,E,Q,D))
 return meta,base,R,E,Q,D
meta,a,F,E,Q,D=series('r01098')
keep=a['ok']&(a['nn_distance']>1.5)&(np.isfinite(F).sum(0)>=37)&(np.nanmedian(F/E,axis=0)>25)
print('matched',keep.sum(),[r['matches'] for r in meta][:6])
F,E,Q,D=(t[:,keep].astype(float) for t in (F,E,Q,D))
ids=a['label'][keep];M=np.nanmedian(F,axis=0);sn=np.nanmedian(F/E,axis=0)
half=ids%2==0
rel=F/M
def correct(rel):
 z=np.array([np.nanmedian(rel[:,(half==h)&(sn>60)],axis=1) for h in (False,True)])
 return rel/z[(~half).astype(int)].T,z
corr,z=correct(rel)
print('cal',z.min(),z.max(),np.percentile(sn,[0,25,50,75,100]))
t=Time([r['start'] for r in meta]);dt=(t-t[0]).sec/60
# Same cadence selection, permit a missing catalog detection, no clock gaps over 6 min.
def windows(T,F):
 rows=[]
 for i in range(len(T)-5):
  if max(np.diff(T[i:i+6]))>6:continue
  mask=(np.arange(len(T))>=i)&(np.arange(len(T))<i+6)
  depth=1-np.nanmedian(F[mask],axis=0)/np.nanmedian(F[~mask],axis=0)
  rows.append((i,np.where(np.sum(np.isfinite(F[mask]),axis=0)>=5,depth,np.nan)))
 return rows
J=int(np.where(ids==957)[0][0])
assert abs(a['ra'][keep][J]-136.353804)<.00001
star=[a['ra'][keep][J],a['dec'][keep][J]]
dist=3600*np.hypot((a['ra'][keep]-star[0])*np.cos(np.deg2rad(star[1])),a['dec'][keep]-star[1])
rows=windows(dt,corr);dep=np.array([r[1] for r in rows])
chosen=next(i for i,(k,v) in enumerate(rows) if '_0051_' in meta[k]['id'])
best=np.nanmax(dep,axis=0);peak=int(np.nanargmax(dep[:,J]))
controls=(sn>=150)&np.isfinite(dep[chosen])&(dist>0)
near=np.argsort(np.where(controls,dist,np.inf))[:40]
same=controls&(sn>.75*sn[J])&(sn<1.25*sn[J])
def compare(m):
 return dict(n=int(m.sum()),fixed=int((dep[chosen,m]>=dep[chosen,J]).sum()),maxAtFixed=int((best[m]>=dep[chosen,J]).sum()),maxAtMax=int((best[m]>=best[J]).sum()),cross=int((best[m]>.02).sum()),mad=mad(best[m]),p95=np.percentile(best[m],95))
stats=dict(position=star,sn=sn[J],controls=compare(controls),similar=compare(same),near=compare(np.isin(np.arange(len(ids)),near)),maxIndex=peak,fixedIndex=chosen,windowCount=len(rows),radius=max(dist[near]),window=[])
for i,(k,v) in enumerate(rows):
 stats['window'].append(dict(start=meta[k]['start'],end=meta[k+5]['end'],seq=int(meta[k]['id'].split('_')[1]),depth=v[J],controlMed=np.nanmedian(v[near]),controlMAD=mad(v[near]),passN=int((v[controls]>.02).sum()),valid=int(np.isfinite(v[controls]).sum())))
print('scan',stats['controls'],stats['similar'],stats['near'],stats['window'][peak],len(rows))
stats['curves']=[]
products=[]
def product(p):
 md=pq.ParquetFile(p).metadata.metadata
 return dict(id=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,created=md[b'roman.meta.file_date'].decode(),parentCreated=md[b'roman.meta.image.file_date'].decode(),url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+p.name)
def extract(k,b):
 r=fil[k];d=3600*np.hypot((b['ra']-star[0])*np.cos(np.deg2rad(star[1])),b['dec']-star[1])
 j=np.argmin(d)
 assert d[j]<.09
 return dict(obs=k,band=r['optical_element'],detector=r['detector'],start=r['exposure_start_time'],offset=d[j],**{x:v[j].item() for x,v in b.items()})
for i,(k,b) in enumerate(load('r01098')):
 row=extract(k,b);row.update(rel=corr[i,J],t=dt[i]);stats['curves'].append(row)
 products.append(product(Path(sys.argv[1])/(k+'_cat.parquet')))
alt=list(load('r01097'));assert len(alt)==42,len(alt)
stats['groups']=[]
for tag in sorted(set(k[-10:] for k,b in alt)):
 data=sorted([(k,b) for k,b in alt if k.endswith(tag)],key=lambda r:fil[r[0]]['exposure_start_time'])
 base=data[0][1];flux=[];errors=[];measure=[]
 for k,b in data:
  products.append(product(Path('raw')/(k+'_cat.parquet')))
  i,ok,d=match(base,b)
  flux.append(np.where(ok,b['psf_flux'][i],np.nan));errors.append(b['psf_flux_err'][i]);measure.append(extract(k,b))
 tt=Time([r['start'] for r in measure]);T=(tt-tt[0]).sec/60
 flux=np.array(flux,dtype=float);sig=np.nanmedian(flux/np.array(errors),axis=0)
 dd=3600*np.hypot((base['ra']-star[0])*np.cos(np.deg2rad(star[1])),base['dec']-star[1])
 j=dd.argmin();m=(sig>120)&(base['nn_distance']>1.5)&(np.isfinite(flux).mean(0)>.85)&(dd>.5)
 ref=flux/np.nanmedian(flux,axis=0)
 scale=np.nanmedian(ref[:,m],axis=1)
 rel=ref[:,j]/scale
 assert np.isfinite(rel).all()
 for k,r in enumerate(measure):r.update(rel=rel[k],t=T[k])
 scans=windows(T,rel[:,None]) if len(T)>6 else []
 stats['curves']+=measure
 g=dict(tag=tag,n=len(T),nControls=int(m.sum()),median=np.median(flux[:,j]),scatter=mad(rel),span=T[-1],strict=sum(r['image_flags']==0 for r in measure),nWindow=len(scans),deepest=max((float(v[0]) for k,v in scans),default=None),largestOffset=max(r['offset'] for r in measure))
 # Each control star also picks its maximum over the same windows.
 if scans:
  test=ref[:,m]/scale[:,None]
  source=windows(T,test)
  mx=np.nanmax(np.stack([v for i,v in source]),axis=0)
  keepctl=(sig[m]>.75*sig[j])&(sig[m]<1.25*sig[j])&np.isfinite(mx)
  g.update(trialN=int(keepctl.sum()),trialAbove=int((mx[keepctl]>=g['deepest']).sum()),trial95=np.percentile(mx[keepctl],95),targetSN=sig[j],controlMax=mx[keepctl].max())
 stats['groups'].append(g);print('group',g)
json.dump(dict(results=stats,products=products),open('out/pulse.json','w'),default=float,allow_nan=False)
np.savez_compressed('out/windows.npz',labels=ids[controls],sn=sn[controls].astype('f4'),depth=dep[:,controls].astype('f4'))
