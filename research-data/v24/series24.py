"""Independent Roman catalog tests. Run from the directory containing raw/."""
import glob,os,json,numpy as np,pyarrow.parquet as pq,csv,gzip
from scipy.spatial import cKDTree
from astropy.time import Time
from pathlib import Path
fil={r['fileSetName']:r for r in json.load(open('obs.json'))['results']}
os.makedirs('out',exist_ok=True)
def load(prefix):
 for p in sorted(glob.glob('raw/'+prefix+'*parquet')):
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
# Fixed time window wholly inside the long run. Different stars set the zero points.
win=np.array([int(r['id'].split('_')[1]) in range(51,57) for r in meta])
def depth(signal):
 return 1-np.nanmedian(signal[win],axis=0)/np.nanmedian(signal[~win],axis=0)
test=np.isfinite(corr[win]).sum(axis=0)>=5
dep=depth(corr)
trial=dep+.03*(1-dep)
threshold=.02
bins=[]
for lo,hi in [(25,60),(60,150),(150,1e8)]:
 m=(sn>=lo)&(sn<hi)&test
 if not m.any():continue
 strict=np.where(Q==0,corr,np.nan)
 good=(np.isfinite(strict).sum(0)>=8)&m
 bins.append(dict(lo=lo,n=int(m.sum()),recovered=int((trial[m]>threshold).sum()),null=int((dep[m]>threshold).sum()),rawMAD=np.median(mad(rel)[m]),mad=np.median(mad(corr)[m]),strictN=int(good.sum()),strictMAD=np.median(mad(strict)[good]) if good.any() else None,pairedMAD=np.median(mad(corr)[good]) if good.any() else None,depthScatter=mad(dep[m])))
for k,r in enumerate(meta):r.update(z0=z[0,k],z1=z[1,k],minutes=dt[k],injected=bool(win[k]))
# Compact, measured sample with all epochs, stratified by reference ID parity.
with gzip.GzipFile('out/curves.csv.gz','wb',mtime=0) as f:
 f.write(b'label,ra_deg,dec_deg,seq,flux_nJy,sigma_nJy,image_flags,offset_as,relative\n')
 for j in np.argsort(ids):
  if j not in np.argsort(ids)[::max(1,len(ids)//90)] and not (test[j] and sn[j]>150 and dep[j]>.02):continue
  for k,r in enumerate(meta):
   if np.isfinite(F[k,j]):f.write(('%d,%.8f,%.8f,%s,%.2f,%.2f,%d,%.5f,%.7f\n'%(ids[j],a['ra'][keep][j],a['dec'][keep][j],r['id'].split('_')[1],F[k,j],E[k,j],Q[k,j],D[k,j],corr[k,j])).encode())
out=dict(track=meta,bins=bins,count=int(keep.sum()),zeroDisagreement=mad(z[0]/z[1]),duration=(Time(meta[-1]['end'])-t[0]).sec/60,largestGap=max(np.diff(dt)))
wide,b,U,V,Qw,Dw=series('r01400')
for k,r in enumerate(wide):
 r['above50']=int(np.nansum(U[k]/V[k]>50))
out['wide']=wide
j=np.where(test&(sn>=150)&(dep>.02))[0][0]
out['outlier']=dict(label=int(ids[j]),ra=a['ra'][keep][j],dec=a['dec'][keep][j],depth=dep[j],sn=sn[j],curve=[round(v,6) if np.isfinite(v) else None for v in corr[:,j]],flags=Q[:,j].tolist())
outlier=out['outlier']
ex={k:[] for k in ['aper02_flux','aper04_flux','x_psf','y_psf','label','nn_distance']}
for key,b in load('r01098'):
 i,ok,d=match(a,b)
 for k in ex:ex[k].append(np.where(ok,b[k][i],np.nan)[keep])
for k,A in ex.items():
 if k=='label':k='catalogLabels'
 A=np.array(A,dtype=float)
 if 'flux' in k:
  B,_=correct(A/np.nanmedian(A,axis=0))
  outlier[k+'Depth']=depth(B)[j]
  A=B
 outlier[k]=[float(x) if np.isfinite(x) else None for x in A[:,j]]
d=np.hypot((a['ra'][keep]-outlier['ra'])*np.cos(np.deg2rad(outlier['dec'])),a['dec'][keep]-outlier['dec'])*3600
near=np.argsort(np.where(test&(sn>100)&(d>0),d,np.inf))[:30]
outlier.update(neighborMAD=mad(dep[near]),neighborMed=np.median(dep[near]),neighborRadius=d[near].max(),strictDepth=(depth(np.where(Q==0,corr,np.nan))[j] if (Q[win,j]==0).any() and (Q[~win,j]==0).any() else None),strictIn=int((Q[win,j]==0).sum()),strictOut=int((Q[~win,j]==0).sum()))
seq=[next(k for k,r in enumerate(meta) if r['id'].split('_')[1]==s) for s in ('0041','0054','0064')]
contr=1-2*corr[seq[1]]/(corr[seq[0]]+corr[seq[2]])
outlier.update(contrast=contr[j],nearContrast=np.nanmedian(contr[near]),nearContrastScatter=mad(contr[near]),nearN=int(np.isfinite(contr[near]).sum()))
c=[]
for key,b in load('r01009'):
 d=np.linalg.norm(xy(b,np.cos(np.deg2rad(-27.8634377)))-3600*np.array([53.1370324*np.cos(np.deg2rad(-27.8634377)),-27.8634377]),axis=1)
 i=np.argmin(d);assert d[i]<.3
 c.append(dict(id=key,offset=d[i],**{k:b[k][i].item() for k in b}))
out['standard']=c
json.dump(out,open('out/series.json','w'),indent=1,default=float,allow_nan=False)
print(bins,wide,c[0])
