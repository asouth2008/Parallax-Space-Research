from skynodes import *
C=Path('continuum');q=pd.read_csv(R/'track_fit.csv');epochs=pd.read_csv(R/'track_epoch.csv');info=json.loads(Path('assets/traces').read_text())
v=[];runs=[];flux=[]
for i,r in q.iterrows():
 for p in sorted(C.glob('id%d*.csv'%int(r.label))):
  file=p.name[5:-4];a=pd.read_csv(p)
  gap=np.linalg.norm(xy(a,r.ra,r.dec),axis=1)
  for k,m in a.iterrows():
   v.append(dict(label=int(r.label),survey=file,ref_id=int(m.get('id',m.get('sequentialid',-1))),ra=m.ra,dec=m.dec,sep=gap[k],closest=k==np.argmin(gap),stellar_flag=m.get('lp_type',m.get('type') if file=='cosmos2015' else np.nan),stellar_chi=m.get('lp_chis'),galaxy_template_z=m.get('lp_zpdf'),query=p.name))
 for d in [100,250,500,1000,1500,2000,5000,10000]:
  runs.append(dict(label=int(r.label),pc_assumed=d,east_kms=.00474047*r.pm_e*d,north_kms=.00474047*r.pm_n*d,speed_kms=.00474047*r.mu*d,lookback_yr=d*3.26156))
main=cat(413)
def filt(f):return f[f.warning_flags.eq(0)&f.image_flags.eq(0)&f.psf_flags.eq(0)&f.psf_flux_err.gt(0)&f.psf_flux.gt(20*f.psf_flux_err)].reset_index(drop=True)
ref=filt(main)
for n in [370,374,411]:
 t=filt(cat(n));k,delta,ok=cross(xy(ref,150,2.2),xy(t,150,2.2),.17)
 a=ref.loc[ok].copy();a['ref_flux']=t.iloc[k[ok]].psf_flux.values;a['ratio']=a.ref_flux/a.psf_flux
 a['frame']=n;flux.append(a[['frame','label','psf_flux','ref_flux','ratio']])
f=pd.concat(flux);save('track_controls',f)
base=f[~f.label.isin([111,221])]
stats=[]
for k,u in base.groupby('frame'):
 for l in [221,111]:
  target=f[(f.label==l)&(f.frame==k)].iloc[0];a=u[u.psf_flux.between(target.psf_flux*.5,target.psf_flux*2)]
  stats.append(dict(label=l,frame=k,N=len(a),raw=target.ratio,median_control=a.ratio.median(),lo=a.ratio.quantile(.16),hi=a.ratio.quantile(.84),relative=target.ratio/a.ratio.median()))
for k,t in [('track_ids',v),('track_scenarios',runs),('track_flux',stats)]:
 d=pd.DataFrame(t);save(k,d);info[k]=compact(d,8)
print(pd.DataFrame(stats))
pack('traces',info)
