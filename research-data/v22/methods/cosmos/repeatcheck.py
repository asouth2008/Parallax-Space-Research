from skynodes import *
b=pd.read_csv(R/'field_motion.csv',dtype={'source_id':str}).set_index('label')
p=pd.read_csv(R/'repeat_pixels.csv')
m=pd.read_csv(R/'repeat_frames.csv').set_index('frame')
fit=pd.read_csv(R/'track_fit.csv').set_index('label')
stamp=np.load('continuum/targets10.npz')
def frame(i):return p[p.frame==i].set_index('label')
def norm(z):
 good=np.isfinite(z)
 v=z-np.nanmedian(z)
 return np.uint8(np.nan_to_num(255*np.arcsinh(50*np.clip(v/np.nanmax(v[35:66,35:66]),0,1))/np.arcsinh(50)))
results=[];refs=[];plates=[];compare=[];checks=[]
for label,idx in [(221,2),(111,3)]:
 t=fit.loc[label];rad=pd.Series(np.linalg.norm(xy(b,t.ra,t.dec),axis=1),index=b.index)
 def pair(i,j,mode):
  # Label zero belongs to the first overlapping COSMOS-Web tile.
  start,end=frame(i),frame(j)
  dt=Time(m.loc[j].date).jyear-Time(m.loc[i].date).jyear
  diff=end[['e','n']]-start[['e','n']]
  ok=(start.contrast>6)&(end.contrast>6)&(start.coverage>.95)&(end.coverage>.95)&(b.anyGaia16>1)&b.source_id.isna()&~b.test&(b.F150W_peaks==1)&(np.hypot(diff.e,diff.n)<160)
  ref=diff[ok].loc[rad[ok].sort_values().index[:60]]
  if len(ref)<10:
   print('few',i,j,len(ref));return
  median=ref.median().values
  raw=diff.loc[label].values
  v=raw-median
  pred=t[['pm_e','pm_n']].values*dt
  alt=raw-ref.iloc[:20].median().values
  errors=np.linalg.norm(ref-median,axis=1)
  refs.append(ref.assign(target=label,first=i,last=j,arcsec=rad.loc[ref.index],error=errors).reset_index())
  results.append(dict(label=label,first=i,last=j,mode=mode,years=dt,N=len(ref),ref68=np.quantile(errors,.68),ref95=np.quantile(errors,.95),east=v[0],north=v[1],pred_e=pred[0],pred_n=pred[1],miss=np.linalg.norm(v-pred),miss20=np.linalg.norm(alt-pred),static_miss=np.linalg.norm(v),raw_e=raw[0],raw_n=raw[1],span=rad.loc[ref.index].max()))
 pair(1,idx,'same filter')
 if label==221:pair(0,idx,'edge repeat')
 pair(idx,8,'Webb to Roman')
 pair(idx+2,8,'long wave to Roman')
 plates.append(np.hstack([norm(stamp[str(label)+'_'+str(i)]) for i in [1,idx,idx+2,6,7,8]]))
 for i,j in [(6,8),(7,8),(1,idx)]:
  a=frame(i);h=frame(j)
  valid=(a.contrast>10)&(h.contrast>10)&(a.coverage>.96)&(h.coverage>.96)&(b.F150W_compact>.68)&(b.F277W_compact>.54)&(~b.index.isin([111,221]))&(b.nn_distance>1.5)
  for k in [4,7,10,15]:
   name='f'+str(k)
   ratio=a[name]/h[name]
   rr=ratio[valid&(a[name]>0)&(h[name]>0)].dropna()
   x=ratio.loc[label];med=rr.median()
   compare.append(dict(label=label,first=i,last=j,radius=k*.04,N=len(rr),raw=x,median=med,relative=x/med,p16=rr.quantile(.16)/med,p84=rr.quantile(.84)/med,rank=(rr<x).mean()))
   checks.append(pd.DataFrame({'label':rr.index,'ratio':rr.values,'target':label,'first':i,'last':j,'radius':k*.04}))
A=pd.DataFrame(results);D=pd.DataFrame(compare);print(A.round(2).to_string(index=False));print(D.round(3).to_string(index=False))
out=np.vstack(plates);cv2.imwrite('/tmp/sequence10.png',cv2.resize(out,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
for n,table in [('repeat_test',A),('repeat_refs',pd.concat(refs)),('aperture_test',D),('aperture_refs',pd.concat(checks))]:save(n,table)
pack('extraLight',dict(image=jpg(out),trials=compact(A),flux=compact(D),frames=compact(m.reset_index().drop(columns=['url','sha256']))))
