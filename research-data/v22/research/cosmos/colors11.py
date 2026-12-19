from fieldlight11 import *
bands=['F062_2026-10-24','F062_2026-11-12','F106','F158','F115W','F444W']
y,x=np.mgrid[-40:41,-40:41]*.05
rr=np.hypot(x,y)
def analyze(V,a):
 sums=[]
 for theta in np.arange(16)*np.pi/8:
  m=np.hypot(x-1.42*np.cos(theta),y-1.42*np.sin(theta))<=a
  sums.append(np.mean(V[:,m],axis=1))
 b=np.array(sums);bg=np.nanmedian(b,axis=0);scatter=np.nanmedian(abs(b-bg),axis=0)*1.4826
 core=V[:,rr<=a]
 s=np.mean(core,axis=1)-bg
 n=np.isfinite(b).sum(0)
 return dict(center_minus_ring=s,ring_MAD_scaled=scatter,controls=n,contrast=np.where((n>=12)&(scatter>0),s/scatter,np.nan))
def color():
 data=[];vs=[]
 for k,band in enumerate(bands):
  d=np.load(C/(band+'.npz'));v=d['V'];vs.append(v)
  for a in [.25,.4]:
   r=q[['name','w_label','z','kpc_arcsec']].copy()
   r['band_date']=band;r['radius_as']=a;r['frame']=d['ix'];r['coverage']=d['c']
   for j,s in analyze(v,a).items():r[j]=s
   data.append(r)
 out=pd.concat(data);save('mosaic_apertures',out)
 f=pd.read_csv(R/'mosaic_frames.csv')
 s=q[['name','z','time','d','kpc_arcsec','w_ra','w_dec','Confidence_level','sep']].copy()
 s['lya_um']=.121567*(1+s.z)
 for k,b in enumerate(bands):
  t=out[(out.band_date==b)&(out.radius_as==.25)]
  s['day'+str(k)]=t.frame.map(f.date);s['c'+str(k)]=t.coverage
  for a in [25,40]:s['b%d_%s'%(k,a)]=out[(out.band_date==b)&(out.radius_as==a/100)].contrast
 save('mosaic_links',s)
 for a in [25,40]:
  t=s[['b%d_%s'%(k,a) for k in range(6)]]
  print(t.count());print(pd.concat([s[['name','z']],t],axis=1).head(9).round(2).to_string(index=False))
  print('both', (t.iloc[:,:2]>3).all(axis=1).sum(),'all',t.notna().all(axis=1).sum())
  print('repeat rank',t.corr(method='spearman').iloc[0,1],'inversions',s[(t.iloc[:,0]>6)&(t.iloc[:,1]<0)|(t.iloc[:,1]>6)&(t.iloc[:,0]<0)].name.values)
 print(s[['c'+str(i) for i in range(6)]].min(axis=1).ge(.95).sum())
 def thumb(v):
  bg=v[(rr>=1.15)&(rr<=1.95)];d=v-np.nanmedian(bg);sigma=np.nanmedian(abs(bg-np.nanmedian(bg)))*1.4826
  if not sigma>0:return np.zeros(v.shape,np.uint8)
  g=max(6,np.nanpercentile(d[rr<.62]/sigma,99))
  return np.uint8(255*np.nan_to_num(np.arcsinh(np.clip((d/sigma+.8)*.53,0,g*.53))/np.arcsinh(g*.53)))
 plates=[np.hstack([thumb(v[i]) for v in vs]) for i in range(len(s))]
 cv2.imwrite('/tmp/colors11.png',np.vstack(plates[:10]))
 assert len(f)==16
 for j in range(47):
  p=np.vstack(plates[j*10:j*10+10])
  pack('cosview%d'%j,'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',p,[cv2.IMWRITE_JPEG_QUALITY,68])[1]).decode())
 pack('coslink',compact(s,8))
if __name__=='__main__':color()
