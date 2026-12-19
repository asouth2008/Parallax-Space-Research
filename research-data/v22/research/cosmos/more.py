from extend import *
from scipy.spatial import cKDTree
def xy(ra,d):return np.c_[(ra-80.4)*1255,(d+69.57)*3600]
metrics=['psf_flux','aper02_flux','aper04_flux']
ref='records/reference_stars.csv'
if not Path(ref).exists():
 v=dict(np.load('../photometry/lc.npz'))
 ok=(v['ds']<.08)&(v['psf_flags']==0)&(v['warning_flags']==0)&(v['image_flags']==0)&(v['nn_distance']>.45)&(v['psf_flux']>0)&(v['aper02_flux']>0)&(v['aper04_flux']>0)&(v['psf_flux']/v['psf_flux_err']>15)
 print(v['times'][0],len(v['times']))
 pd.DataFrame(dict(ra=v['ra'][:,0],dec=v['dec'][:,0],count=ok.sum(1),nn=v['nn_distance'][:,0],**{k:np.nanmedian(v[k],axis=1) for k in metrics})).to_csv(ref,index=False)
v=pd.read_csv(ref);pos=xy(v.ra,v.dec);flux=v.psf_flux
samp=pd.read_csv('records/tracked.csv').target.values-1
refs={}
for i in samp:
 d=np.linalg.norm(pos-pos[i],axis=1)
 refs[i]=np.where((d<55)&(d>2)&(flux<flux[i]*1.8)&(flux>flux[i]/1.8)&(v['count']>=29)&(v.nn>.6))[0]
ans=[];tests=[]
with ZipFile(dest) as z:
 for r in pd.read_csv('records/manifest.csv').itertuples():
  if not(r.band=='F146' and r.name[:6] in ['r01006','r01028','r01041','r01047']):continue
  a=decode(z,r);q=xy(a['ra'],a['dec']);tree=cKDTree(q);d,j=tree.query(pos)
  m=d<.1;shift=np.median((q[j]-pos)[m],0) if m.sum()>=30 else np.zeros(2)
  d,j=tree.query(pos+shift)
  good=np.select([d>=.08,(a['psf_flags'][j]!=0)|(a['image_flags'][j]!=0)|(a['warning_flags'][j]!=0),~(a['nn_distance'][j]>.45),~((a['psf_flux_err'][j]>0)&(a['psf_flux'][j]/a['psf_flux_err'][j]>15)),~np.all([a[k][j]>0 for k in metrics],0)],['no close match','flags','crowding','SNR','flux'],default='pass')
  ratios=np.array([a[k][j]/v[k].values for k in metrics])
  h=(pd.Timestamp(r.time)-pd.Timestamp('2026-11-29T23:22:44.759')).total_seconds()/3600
  for i in samp:
   use=refs[i][good[refs[i]]=='pass']
   reason=good[i] if good[i]!='pass' or len(use)>=12 else 'controls'
   tests.append([i+1,r.name,r.time,m.sum(),*shift,d[i],len(use),reason])
   if reason!='pass':continue
   cc=ratios[:,use];cor=np.median(cc,1);err=1.4826*np.median(abs(cc/cor[:,None]-1),1)
   ans.append([i+1,r.name,r.time,h,0,a['label'][j[i]],d[i],len(use),*[a[k][j[i]] for k in metrics],*(ratios[:,i]/cor),*err])
out=pd.DataFrame(ans,columns=pd.read_csv('records/extra.csv',nrows=0).columns)
out.to_csv('records/extension.csv',index=False)
t=pd.DataFrame(tests,columns='target file utc anchors east_shift north_shift distance_arcsec controls result'.split());t.to_csv('records/extension_quality.csv',index=False)
print(len(out),out.target.nunique(),t.result.value_counts())
for i in [20186,11969]:
 print(i,t[t.target==i].groupby([t.utc.str[:10],'result']).size())
