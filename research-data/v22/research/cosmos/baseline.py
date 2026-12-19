from beammotion import *
import scipy.ndimage as ndi
b=pd.read_csv(R/'field_motion.csv',dtype={'source_id':str})
s=b[b.test].sort_values('primary_offset',ascending=False)
imgs=dict(np.load(C/'hunt.npz'))
old={};fr=[];results=[];refs=[]
def evaluate(u):
 if not np.isfinite(u).any():return [np.nan]*3
 bg=u[(r>34)&(r<49)&np.isfinite(u)]
 if len(bg)<1000:return [np.nan]*3
 noise=1.4826*np.median(abs(bg-np.median(bg)))
 if noise<=0:return [np.nan]*3
 z=np.nan_to_num((u-np.median(bg))/noise)
 v=gaussian_filter(z,1.0);yy,xx=np.unravel_index(np.argmax(np.where(r<33,v,-np.inf)),v.shape)
 i=xx-50;j=yy-50
 for _ in range(6):
  w=np.exp(-((X-i)**2+(Y-j)**2)/(2*2.5**2))*np.maximum(z,0)
  i=(w*X).sum()/w.sum();j=(w*Y).sum()/w.sum()
 return [-40*i,-40*j,v[yy,xx]]
def process(p):
 with fits.open(p) as f:
  h=f[0].header;date=h['DATE-OBS'];yr=Time(date).jyear
  print(p.name,date,h.get('FILTER1'),h.get('FILTER2'),f[1].shape,flush=True)
  sw=WCS(f[1].header);a=b.ra.values;d=b.dec.values
  u,v=sw.all_world2pix(a,d,0);e,t=sw.all_world2pix(a+.04/(3600*np.cos(np.deg2rad(d))),d,0);n,w=sw.all_world2pix(a,d+.04/3600,0)
  arr=f[1].data.astype('f');arr[f['WHT'].data<=0]=np.nan
  def expand(o,j,k):return o[:,None,None]+(o-j)[:,None,None]*X+(o-k)[:,None,None]*Y
  grid=sample(arr,expand(u,e,n),expand(v,t,w));old[p.name]=grid[s.index]
  fr.append(dict(product=p.name,date=date,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),url=Path(str(p)+'.url').read_text()))
 m=pd.DataFrame([evaluate(z) for z in grid],columns=['ee','nn','peak'])
 delta=np.c_[b.F158_east-m.ee,b.F158_north-m.nn]
 A=np.c_[np.ones(len(b)),xy(b,150.075,2.215)/100]
 keep=(m.peak>5)&(b.F158_contrast>8)&~b.test&(b.anyGaia16>2)&(np.linalg.norm(delta,axis=1)<300)&(b.F150W_peaks==1)
 first=keep.copy()
 for loop in range(4):
  coef=np.linalg.lstsq(A[keep],delta[keep],rcond=None)[0];off=delta-A@coef;err=np.linalg.norm(off,axis=1)
  keep=first&(err<max(80,2.6*np.nanmedian(err[keep])))
 print('refs',keep.sum(),flush=True)
 if keep.sum()<10:return
 for i in np.where(first)[0]:refs.append([p.name,b.label[i],m.ee[i],m.nn[i],m.peak[i],off[i,0],off[i,1],bool(keep[i])])
 for l,r0 in s.iterrows():
  if not np.isfinite(err[l]):continue
  near=np.hypot(*(A[keep,1:]-A[l,1:]).T)
  tau=2026.932-yr;base=2026.932-Time(frames.date.iloc[int(r0.F150W_frame)]).jyear
  pred=np.array([r0.primary_east,r0.primary_north])*tau/base;med=np.median(delta[keep],axis=0)
  results.append(dict(label=r0.label,product=p.name,date=date,years=tau,peak=m.peak[l],x_mas=m.ee[l],y_mas=m.nn[l],n_ref=keep.sum(),n_within60=sum(near<.6),ref68=np.percentile(err[keep],68),ref95=np.percentile(err[keep],95),de=off[l,0],dn=off[l,1],emp_e=off[l,0]/tau,emp_n=off[l,1]/tau,pred_e=pred[0],pred_n=pred[1],miss=np.linalg.norm(off[l]-pred),stationary_miss=err[l],translation_e=delta[l,0]-med[0],translation_n=delta[l,1]-med[1]))
for p in sorted(C.glob('hst*.fits')):process(p)
l=pd.DataFrame(results);save('old_frames',pd.DataFrame(fr));save('old_positions',l);save('old_references',pd.DataFrame(refs,columns='product label x_mas y_mas peak residual_e residual_n retained'.split()))
print(l[l.label.isin([221,111,1069,259])].drop(columns=['product','x_mas','y_mas']).round(2).to_string(index=False))
np.savez(C/'old.npz',**old)
