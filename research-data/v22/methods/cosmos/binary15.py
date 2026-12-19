from hst15 import *
def dual(ims):
 frames=[];rows=[];target=np.array([.16,-.08])
 for key in ['hst','red']:
  z=[ims[key+v] for v in ['04','38','39']];X=[peaks(a) for a in z]
  j,u,good=cross(X[0],X[1],.06);l,w,other=cross(X[0],X[2],.06)
  ok=good&other&(cKDTree(X[0]).query(X[0],k=2)[0][:,1]>.42)&(cKDTree(X[1]).query(X[1][j],k=2)[0][:,1]>.42)
  ok&=np.linalg.norm(X[0]-target,axis=1)>.9
  controls=X[0][ok]
  for r in [.12,.16,.20]:
   f,g,h=np.array([aper(a,np.vstack([target,controls]),r) for a in z])
   keep=(f>.3)&(g>.3)&(h>.3)&(f<40)&(g<40)&(h<40);keep[0]=False
   for i,b in enumerate([g,h]):
    v=b[keep]/f[keep]
    rows.append([key,r,i+1,f[0],b[0],b[0]/f[0],len(v),*np.percentile(v,[16,50,84]),b[0]/f[0]/np.median(v)])
   frames.append(pd.DataFrame(dict(filter=key,r=r,e=controls[keep[1:],0],n=controls[keep[1:],1],first=f[keep],may21=g[keep],may30=h[keep])))
 refs=pd.concat(frames);s=pd.DataFrame(rows,columns='filter radius visit early late ratio n p16 median p84 normalized'.split())
 print(s.round(4).to_string(index=False));print(refs.groupby(['filter','r']).size())
 x,y=[refs[(refs['filter']==k)&(refs.r==.16)].reset_index(drop=True) for k in ['hst','red']]
 j,d,ok=cross(x[['e','n']].values,y[['e','n']].values,.06)
 a=x[ok].reset_index(drop=True).copy();b=y.iloc[j[ok]].reset_index(drop=True)
 for v in ['first','may21','may30']:a['red_'+v]=b[v]
 a['ra'],a['dec']=world(a.e,a.n)
 for k in ['','red_']:
  for suffix,den in [('short','may21'),('long','first')]:
   u=a[k+'may30']/a[k+den];a[k+suffix]=u/u.median()
 a['coherent']=np.where(np.log(a.short)*np.log(a.red_short)>0,np.minimum(abs(np.log(a.short)),abs(np.log(a.red_short))),0)
 a=a.sort_values('coherent',ascending=False).reset_index(drop=True);print(a[['e','n','short','red_short','long','red_long']].head(6).round(3));print(len(a))
 return dict(optical_test=s,optical_stars=a,optical_controls=refs)
def synth():
 z=pd.read_csv(R/'ifu_bins.csv');bands=['F158','F184','F277W','F360M'];est=[]
 for i,b in enumerate(bands):
  v=Table.read(V/(b+'.xml'),format='votable');x=v['Wavelength'].data/1e4;y=v['Transmission'].data
  h=z[z.id.isin([[0],[1],[1,2],[2]][i])].sort_values('um')
  near=cKDTree(h.um.values[:,None]).query(x[:,None])[0];mask=near<.015
  weight=np.gradient(x)*y/x;frac=weight[mask].sum()/weight.sum()
  est.append([b,frac,*[np.average(np.interp(x[mask],h.um,h[m]),weights=weight[mask]) for m in ['u16','u22','u30']]])
 return pd.DataFrame(est,columns='band covered u16 u22 u30'.split())
def phot(a,px,center):
 y,x=np.indices(a.shape);u,v=center
 for i in range(3):
  d=np.hypot(x-u,y-v)*px;bg=np.nanmedian(a[(d>.42)&(d<.65)])
  wt=np.where(d<.18,np.nan_to_num(a-bg).clip(0),0)
  u,v=(x*wt).sum()/wt.sum(),(y*wt).sum()/wt.sum()
 d=np.hypot(x-u,y-v)*px;bg=np.nanmedian(a[(d>.42)&(d<.65)])
 f=[]
 for radius in [.16,.22,.30]:
  wt=np.mean([np.hypot(x-u+dx,y-v+dy)*px<radius for dx in np.arange(-.45,.46,.1) for dy in np.arange(-.45,.46,.1)],axis=0)
  f.append(np.nansum(wt*(a-bg))*px**2/(wt[np.isfinite(a)].sum()/wt.sum()))
 return [u,v,*f]
def infrared(ims):
 stamps=np.load(V/'roman.npz');t=[]
 for k in stamps:
  if k.startswith('f062'):continue
  a=stamps[k]*1e12/206264.806**2
  t.append([k,k[:4].upper(),*phot(a,.06,[100-.16/.06,100+.08/.06])])
 for k in ['o001_f277w','o015_f360m']:
  if k not in ims:continue
  t.append([k,k[5:].upper(),*phot(ims[k],.05,[400-.16/.05,400+.08/.05])])
 a=pd.DataFrame(t,columns='id band cx cy u16 u22 u30'.split());b=synth();print(a.round(2).to_string(index=False));print(b.round(3))
 for m in ['u16','u22','u30']:
  b['new'+m]=b.band.map(a.groupby('band')[m].median());b['ratio'+m]=b['new'+m]/b[m]
 print(b[['band','ratiou16','ratiou22','ratiou30']])
 return dict(ulx_flux=a,ulx_compare=b)
if __name__=='__main__':
 t,ims=reduce()
 for k,a in dict(**t,**dual(ims),**infrared(ims)).items():save(k,a)
