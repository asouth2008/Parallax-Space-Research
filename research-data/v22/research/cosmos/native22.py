from skynodes import *
D=Path('vault22')
def cut():
 t=pd.read_csv(R/'brick_visits.csv');b=pd.read_csv(R/'brick_stars.csv')
 b=b[(b.near>5)&b.id.isin(pd.read_csv(R/'brick_measures.csv').id.unique())];out=[];images={};dq=[]
 for r in t.itertuples():
  if '158' in r.visit:continue
  p=D/r.url.split('=')[-1];assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==r.sha
  with asdf.open(p) as f:
   v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
   M=cv2.invertAffineTransform(np.array([[r.xx,r.xy,r.tx],[r.yx,r.yy,r.ty]]));u=cv2.transform(b[['x','y']].values[None],M)[0]
   X,Y=w.invert(266.535-(u[:,0]-120)*.088/3600/np.cos(np.radians(-28.705)),-28.705-(u[:,1]-120)*.088/3600,with_bounding_box=False)
   x0=max(0,int(X.min())-9);y0=max(0,int(Y.min())-9);s=np.s_[y0:int(Y.max())+10,x0:int(X.max())+10]
   z=np.array(v['data'][s])*fac;q=np.array(v['dq'][s])
   for id,x,y in zip(b.id,X,Y):
    i,j=round(x)-x0,round(y)-y0;cut=np.s_[j-7:j+8,i-7:i+8]
    if z[cut].shape!=(15,15):continue
    out.append([r.visit,id,x,y]);images[str(len(out))]=z[cut];dq.append(q[cut])
 np.savez_compressed(D/'stamps.npz',img=np.stack(list(images.values())),dq=np.stack(dq))
 pd.DataFrame(out,columns='visit id x y'.split()).to_csv(D/'positions.csv',index=False)
def check():
 from brick21 import img
 f=np.load(D/'stamps.npz');a=pd.read_csv(D/'positions.csv');ys,xs=np.mgrid[-7:8,-7:8];out=[];pics={}
 for r in a.itertuples():
  z=f['img'][r.Index].copy();q=f['dq'][r.Index];z[(q&3)>0]=np.nan
  x=xs+round(r.x)-r.x;y=ys+round(r.y)-r.y;d=np.hypot(x,y);ok=np.isfinite(z)
  if r.id in (22,24,38,68):pics[str(r.id)+r.visit]=img(z)
  if not ok[d<=2.6].all():continue
  sky=(d>3)&(d<5.45)&ok
  if sky.sum()<40:continue
  def bg():
   F=np.stack([np.ones_like(x),x,y],axis=-1);h=F[sky];v=z[sky];m=np.ones(len(v),bool)
   for _ in range(4):
    p=np.linalg.lstsq(h[m],v[m],rcond=None)[0];res=v-h@p;med=np.median(res);scale=max(.12,1.4826*np.median(abs(res-med)));m=abs(res-med)<2.5*scale
   return F@p,scale
  plane,noise=bg();med=np.nanmedian(z[sky]);core=np.where(d<2.1,(z-plane).clip(0),0);shift=np.hypot((x*core).sum(),(y*core).sum())/core.sum()
  vals=[np.nansum((z-g)*np.clip(h+.5-d,0,1)) for g in [med,plane] for h in [1.45,2.05]]
  out.append([r.id,r.visit,int(r.visit[1:4]),int(r.visit[-2:]),'10-19' in r.visit or '10-20' in r.visit,shift,noise,np.count_nonzero(q[d<2.55]),plane[7,7],np.ptp(plane)/14,*vals])
 a=pd.DataFrame(out,columns='id visit band chip late shift noise flagged background slope small large tilt wide'.split());a['ok']=(a['shift']<=.45)&(a.wide>45*a.noise)&(a.small>0)&(a.tilt>0)&(a.large>0)
 print(a[a.id.isin([38,22,24])].round(2).to_string(index=False));save('brick_native',a)
 b=pd.read_csv(R/'brick_stars.csv').set_index('id');out=[]
 for band in [184,213]:
  v=a[a.band==band]
  for chip in [10,11]:
   u=v[(v.chip==chip)&~v.late].merge(v[v.late],on='id',suffixes=('','2'))
   good=u.ok&u.ok2;ind=cKDTree(b.loc[u.id[good],['x','y']].values).query(b.loc[u.id,['x','y']].values,k=31)[1]
   d=[]
   for k in ['small','large','tilt','wide']:
    z=-2.5*np.log10(u[k+'2'].values/u[k].values);idx=ind[:,:30].copy();idx[good]=ind[good,1:]
    d.append(100*(10**(-.4*(z-np.median(z[good][idx],axis=1)))-1))
   for i,id in enumerate(u.id):out.append([id,band,chip,good.iloc[i],*[g[i]for g in d]])
 o=pd.DataFrame(out,columns='id band chip reliable small large tilt wide'.split());print(o[o.id.isin([38,22,24])].round(2).to_string(index=False));save('brick_retest',o)
 p=o[o.reliable].pivot(index='id',columns=['band','chip'],values=['small','large','tilt','wide']).dropna()
 print('all native',len(p),'pass',(p[(p.min(axis=1)>10)|(p.max(axis=1)<-10)]).index.tolist())
 m=json.loads(Path('assets/check22').read_text());m.update(stamps=pics,tests=compact(o[o.id.isin([22,24,38,68])]),npass=len(p));pack('check22',m)
if __name__=='__main__':cut();check()
