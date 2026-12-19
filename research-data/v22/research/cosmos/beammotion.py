from beamplates import *
q=pd.read_csv(R/'beam_sources.csv',dtype={'source_id':str});frames=pd.read_csv(R/'beam_frames.csv')
cube=dict(np.load(C/'beam.npz'))
Y,X=np.mgrid[-50:51,-50:51];r=np.hypot(X,Y)
def prep(v):
 ok=np.isfinite(v);bg=v[ok&(r>29)&(r<46)]
 if len(bg)<1300 or ok[r<16].mean()<.97:return None
 v=np.where(ok,v-np.median(bg),0)
 noise=1.4826*np.median(abs(bg-np.median(bg)))
 if noise<=0:return None
 return v/noise,noise
def mono(v):
 z=prep(v)
 if z is None:return np.zeros_like(v,dtype='uint8')
 a=z[0];m=max(8,np.max(a[r<15]))
 return np.uint8(255*np.arcsinh(np.clip(a+.6,0,m))/np.arcsinh(m))
def center(v,rad=7):
 z=prep(v)
 if z is None:return [np.nan]*5
 a=z[0];s=gaussian_filter(a,1.35)
 y,x=np.unravel_index(np.where(r<11,s,-np.inf).argmax(),s.shape)
 peak=s[y,x];u=x-50;w=y-50
 for j in range(6):
  g=np.exp(-.5*((X-u)**2+(Y-w)**2)/(rad*.55)**2)*np.maximum(a,0)
  u,w=(g*X).sum()/g.sum(),(g*Y).sum()/g.sum()
 d=np.hypot(X-u,Y-w);inside=a[d<=rad].sum()
 return [-u*40,-w*40,peak,float(inside),z[1]]
def peaks(v):
 z=prep(v)
 if z is None:return [np.nan]*6
 a=gaussian_filter(z[0],.92);p=(maximum_filter(a,5)==a)&(a>=4)&(r<=13)
 y,x=np.where(p);order=np.argsort(-a[p])
 if len(order)==0:return [0]+[np.nan]*5
 j=order[0];k=[i for i in order[1:] if np.hypot(x[j]-x[i],y[j]-y[i])>=4 and a[y[i],x[i]]>=.25*a[y[j],x[j]]]
 if not k:return [1,x[j],y[j]]+[np.nan]*3
 i=k[0];return [2,x[j],y[j],x[i],y[i],.04*np.hypot(x[j]-x[i],y[j]-y[i])]
def sheet(a):
 return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,74])[1]).decode()
def measure():
 b=q.copy();im=[]
 for k in cube:
  print(k,np.sum(q[k+'_coverage']>.95))
  codes=['east','north','contrast','aperture','noise']
  b[[k+'_'+v for v in codes]]=[center(z) for z in cube[k]]
 for k in ['F150W','F277W']:
  b[[k+'_'+v for v in ['peaks','x1','y1','x2','y2','gap']]]=[peaks(z) for z in cube[k]]
  im.append((k,b[k+'_peaks'].value_counts().to_dict()))
 print(im)
 b['dt']=(pd.Timestamp('2026-12-07')-pd.to_datetime(b.F150W_frame.map(frames.date))).dt.days/365.25
 b['de']=b.F158_east-b.F150W_east;b['dn']=b.F158_north-b.F150W_north
 b['pred_e']=b.pmra*b.dt;b['pred_n']=b.pmdec*b.dt
 b['valid']=b.F150W_contrast.ge(6)&b.F158_contrast.ge(6)&b.F150W_coverage.gt(.96)&b.F158_coverage.gt(.96)&b.F150W_peaks.eq(1)
 b['ref']=b.valid&b.z.notna()&b.F277W_peaks.eq(1)&(np.hypot(b.de,b.dn)<200)
 for k,t in b.groupby('F150W_frame'):
  f=t[t.ref]
  if len(f)<8:continue
  x,y=f.de.median(),f.dn.median()
  err=np.hypot(f.de-x,f.dn-y);idx=t.index
  b.loc[idx,'ref_n']=len(f);b.loc[idx,'ref68']=err.quantile(.68);b.loc[idx,'ref95']=err.quantile(.95)
  b.loc[idx,'east']=t.de-x;b.loc[idx,'north']=t.dn-y
 b['motion_resid']=np.hypot(b.east-b.pred_e,b.north-b.pred_n)
 b['offset']=np.hypot(b.east,b.north)
 b['aligned_two']=False
 for i,t in b[(b.F150W_peaks==2)&(b.F277W_peaks==2)].iterrows():
  a=np.array([t.F150W_x1,t.F150W_y1,t.F150W_x2,t.F150W_y2]).reshape(2,2)
  v=np.array([t.F277W_x1,t.F277W_y1,t.F277W_x2,t.F277W_y2]).reshape(2,2)
  b.loc[i,'aligned_two']=min(np.linalg.norm(a-xx,axis=1).max() for xx in [v,v[::-1]])<=2.5
 print(b[b.source_id.notna()][['pm','F150W_frame','valid','ref_n','ref95','offset','east','north','pred_e','pred_n','motion_resid']].round(1).head(14).to_string())
 print(b.groupby('F150W_frame').ref.sum())
 print('aligned',b[b.aligned_two].index.tolist())
 print('ref',b.ref.sum(),'full',sum((b.F150W_coverage>.95)&(b.F277W_coverage>.95)&(b.F106_coverage>.95)&(b.F158_coverage>.95)&b.z.notna()))
 save('beam_centroids',b)
 arr=[]
 for i in range(len(q)):
  a=np.hstack([mono(cube[k][i]) for k in ['F150W','F277W','F106','F158']]);arr.append(a)
  if i%24==23 or i==len(q)-1:
   pack('stamps'+str(i//24),sheet(np.vstack(arr[-(i%24+1):])))
 show=[0,1,2,3,470,471]+list(b[b.aligned_two].index)[:8]
 cv2.imwrite('/tmp/beams.jpg',np.hstack([np.vstack([arr[i] for i in z]) for z in np.array_split(show[:len(show)//2*2],2)]))
 pack('beamInfo',{'frames':compact(frames[['band','date','product']]),'items':compact(b,8)})
if __name__=='__main__':measure()
