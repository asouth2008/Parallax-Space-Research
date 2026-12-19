from nucleus19 import *
def aperture(z,x,y):
 i,j=round(x),round(y);sub=z[j-5:j+6,i-5:i+6]
 a,b=np.mgrid[-5:6,-5:6];r=np.hypot(a+j-y,b+i-x)
 sky=sub[(r>=3.2)&(r<=5)]
 bg=np.nanmedian(sky);sig=max(.15,1.4826*np.nanmedian(abs(sky-bg)))
 vals=[]
 for radius in [1.55,2.25]:
  w=np.clip(radius+.5-r,0,1)
  if np.isnan(sub[w>0]).any() or np.isfinite(sky).mean()<.8:return [np.nan]*4
  flux=np.nansum((sub-bg)*w)
  vals.extend([flux,flux/(sig*np.sqrt((w*w).sum()+w.sum()**2/len(sky)))])
 return vals
def cloud():
 p=peaks(A[keys('sgrb','f480m')[0]],5)
 p=p[(p[:,:2].min(axis=1)>7)&(p[:,:2].max(axis=1)<393)]
 d=pd.DataFrame(p,columns=['x','y','height']);d['id']=d.index+1
 d['near']=cKDTree(p[:,:2]).query(p[:,:2],k=2)[0][:,1]
 d['ra']=266.84-(d.x-200)*.11/3600/np.cos(np.radians(-28.38));d['dec']=-28.38-(d.y-200)*.11/3600
 m=[];imgs={};layers={}
 for r in meta:
  if r['field']!='sgrb' or not r['coverage']:continue
  k=r['key'];z=A[k];q=peaks(z,2);M,n,scatter=align(p,q,35)
  b=move(z,M);f='b405' if 'f405n' in k else 'b'+k.split('f')[-1][:3]
  if f=='b213' and 'wfi' in k:f+=k.split('_')[1][-2:]
  if f in imgs:f+='a' if f+'a' not in imgs else 'b'
  imgs[f]=[r['date'][:16],pix(b)];layers[f]=b
  m.append([f,k,len(q),n,scatter,*M.ravel()])
  if f in ['b770','b360','b158','b184']:continue
  xy=transform(p,cv2.invertAffineTransform(M))
  d[[f,f+'s',f+'w',f+'ws']]=np.array([aperture(z,x,y) for x,y in xy])
 def color(t):
  a,b,c=[d[k+t] for k in ['b410','b466','b480']]
  return -2.5*np.log10(b/(a*.2+c*.8))
 d['depth']=color('');d['wide']=color('w')
 d['quality']=(d.near>=4.5)&(d[[k+v for k in ['b410','b466','b480'] for v in ['s','ws']]].min(axis=1,skipna=False)>10)&(abs(d.depth-d.wide)<.08)
 d['roman']=(d.b213s>10)&(d.b213ws>10)
 d['repeat']=d.quality.copy()
 for f in ['b480','b212']:
  use=d.quality&(d[[k+v for k in [f,f+'a',f+'b'] for v in ['s','ws']]].min(axis=1,skipna=False)>12)
  for t in ['','w']:
   for v in ['a','b']:
    c=-2.5*np.log10(d[f+v+t]/d[f+t]);d['dm'+f[1:]+v+t]=c-c[use].median()
  u=d[['dm'+f[1:]+v for v in ['a','b','aw','bw']]]
  d['spread'+f[1:]]=u.max(axis=1)-u.min(axis=1);d['change'+f[1:]]=u.median(axis=1)
  d['repeat']&=use&(d['spread'+f[1:]]<.1)
 save('cloud_stars',d);save('cloud_frames',pd.DataFrame(m,columns='layer product peaks inliers med_px xx xy tx yx yy ty'.split()))
 g=d[d.quality].sort_values('depth',ascending=False);h=g[g['repeat']]
 print(len(d),len(g),g.roman.sum(),g.depth.quantile([.1,.5,.9]),len(h))
 print(g[['id','x','y','depth','wide','roman']].head(6))
 print(h.iloc[np.argsort(-np.abs(h.change480.values))[:8]][['id','x','y','change212','change480','depth','spread480']])
 bgr=[]
 for k in ['b212','b405','b770']:
  b=layers[k];lo,hi=np.nanpercentile(b,[3,99.94]);bgr.append(np.uint8(255*np.arcsinh(np.nan_to_num((b-lo)/(hi-lo)).clip(0,1)*36)/np.arcsinh(36)))
 rgb=np.dstack(bgr);rgb[~np.isfinite(layers['b212']+layers['b405']+layers['b770'])]=[77,23,60]
 imgs['color']=['2024-09',jpg(rgb)]
 pack('cloud19',dict(images=imgs,stars=compact(g['id x y ra dec depth wide repeat roman change212 change480 spread480 spread212 b410 b466 b480'.split()],7),n=len(d),median=g.depth.median(),nrep=len(h)))
if __name__=='__main__':cloud()
