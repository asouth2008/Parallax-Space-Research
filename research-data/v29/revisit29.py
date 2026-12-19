"""Independent Roman catalog tests. Run from the directory containing raw/."""
import glob,os,json,numpy as np,pyarrow.parquet as pq,csv,gzip
from scipy.spatial import cKDTree
from astropy.time import Time
from pathlib import Path
import sys,hashlib
fil={r['fileSetName']:r for r in json.load(open('raw/rgoal.json'))['results']} if '--extract' in sys.argv else {}
os.makedirs('out',exist_ok=True)
def load(prefix):
 for p in sorted((glob.glob('raw/'+prefix+'*parquet') if prefix!='r01098' else glob.glob('raw/r01098*parquet'))):
  if (fil[Path(p).name.split('_cat')[0]]['exposure_start_time'][:10]=='2026-12-18')!=('--first' in sys.argv):continue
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
  j=np.argmin(np.hypot((b['ra']-136.35380362)*.341,b['dec']+70.06509319));path=Path('raw',key+'_cat.parquet');r=fil[key];meta.append(dict(sha256=hashlib.file_digest(path.open('rb'),'sha256').hexdigest(),created=pq.read_schema(path).metadata[b'roman.meta.file_date'].decode(),filedate=r['filedate'],context=r['crds_context'],x=b['x_psf'][j].item(),y=b['y_psf'][j].item(),id=key,start=r['exposure_start_time'],end=r['exposure_end_time'],matches=int(ok.sum()),offset95=np.percentile(d[ok],95) if ok.any() else None,rows=len(b['ok']),eligible=int(b['ok'].sum()),ra=r['ra'],dec=r['dec']))
 R,E,Q,D=map(np.array,(R,E,Q,D))
 return meta,base,R,E,Q,D
suffix='train' if '--first' in sys.argv else 'control29'
if '--extract' in sys.argv:
 meta,a,F,E,Q,D=series('r01098')
 keep=a['ok']&(a['nn_distance']>1.5)&(np.isfinite(F).sum(0)>=.85*len(F))&(np.nanmedian(F/E,axis=0)>25)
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

 ra=a['ra'][keep];dec=a['dec'][keep];dr=3600*np.hypot((ra-136.35380362)*.341,dec+70.06509319)
 J=dr.argmin();assert dr[J]<.09
 ix=np.argsort(abs(np.log(sn/sn[J])))[:320]
 print('sn',sn[J],sn[ix].min(),sn[ix].max(),dr[J],ids[J],ra[J],dec[J])
 np.savez_compressed('out/'+suffix+'.npz',ra=ra[ix],dec=dec[ix],ids=ids[ix],sn=sn[ix],flux=corr[:,ix].astype('f4'),target=F[:,J],error=E[:,J],Z=z)
 json.dump(meta,open('out/'+suffix+'.json','w'),default=float)
m=np.load('out/'+suffix+'.npz')
meta=json.load(open('out/'+suffix+'.json'));corr=m['flux'].astype(float)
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

rows=windows(dt,corr)
tab=np.array([r[1] for r in rows])
mx=np.nanmax(tab,0)
i=rows[np.nanargmax(tab[:,0])][0]
r=dict(first=meta[0]['start'],last=meta[-1]['end'],t=dt.tolist(),flux=corr[:,0].tolist(),start=i,depth=mx[0],controls=len(mx)-1,exceed=int((mx[1:]>=mx[0]).sum()),p95=np.nanpercentile(mx[1:],95),n=len(rows),sn=m['sn'][0],lo=m['sn'].min(),hi=m['sn'].max(),valid=int(np.isfinite(corr[:,0]).sum()),pos=[m['ra'][0],m['dec'][0]],at=meta[i]['start'],x=np.percentile([v['x'] for v in meta],[0,100]).tolist(),y=np.percentile([v['y'] for v in meta],[0,100]).tolist())
print({k:v for k,v in r.items() if k not in ('t','flux')})
print([(j,m['start']) for j,m in enumerate(meta) if '14:2' in m['start'] or '14:3' in m['start']])
r['flux']=[v if np.isfinite(v) else None for v in r['flux']]
json.dump(r,open('out/'+suffix+'_scan.json','w'),allow_nan=False)
