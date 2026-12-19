from beamplates import *
from scipy.ndimage import median_filter
j=pd.read_csv('../photometry/jets.csv').rename(columns={'ra_deg':'ra','dec_deg':'dec','published_PA_deg':'pa'})[['MHO','ra','dec','pa']]
y,x=np.mgrid[-140:141,-140:141]*.08
a=j.ra.values[:,None,None]-x/(3600*np.cos(np.deg2rad(j.dec.values[:,None,None])))
d=j.dec.values[:,None,None]-y/3600
P=[];V={}
for k in ['f444w','f470n']:
 p=next(C.glob('*'+k+'.fits'))
 with fits.open(p) as f:
  sw=WCS(f[1].header);u,v=sw.all_world2pix(a,d,0);arr=f[1].data.astype('f')
  arr[f['WHT'].data<=0]=np.nan
  assert f[1].header['BUNIT']=='MJy/sr' and f[0].header['FILTER']=='F444W' and f[0].header['PUPIL']==('F470N' if k=='f470n' else 'CLEAR')
  P.append(dict(product=p.name,url=Path(str(p)+'.url').read_text(),filter=f[0].header['FILTER'],pupil=f[0].header['PUPIL'],date=f[0].header['DATE-OBS'],sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()))
  V[k]=sample(arr,u,v)
save('jet_frames',pd.DataFrame(P))
def squash(v):
 lo,hi=np.nanpercentile(v,[1,99.7])
 return np.uint8(255*np.nan_to_num(np.arcsinh(np.clip((v-lo)/(hi-lo),0,1)*9)/np.arcsinh(9)))
def blur(v,w):return gaussian_filter(np.nan_to_num(v),w)
sig=[];sources=pd.read_csv('records/cliff_sources.csv');sources=sources[sources.secure&sources.cls.eq(0)].copy()
for i,r in j.iterrows():
 z=V['f470n'][i];c=V['f444w'][i];ok=np.isfinite(c+z)
 sep=xy(sources,r.ra,r.dec);t=np.hypot(*sep.T)
 cand=t.argmin();j.loc[i,'near_seq']=sources.iloc[cand].seq;j.loc[i,'near_arcsec']=t[cand]
 j.loc[i,'coverage']=ok.mean()
 for amp in [.8,1.,1.2]:
  diff=z-amp*c
  residual=blur(diff,1.4)-blur(diff,12)
  good=(blur(ok.astype(float),12)>.99)&(np.hypot(x,y)<9.8)&(np.hypot(x,y)>1.)
  if amp==1:
   j.loc[i,'p99']=np.nanpercentile(residual[good],99) if good.any() else np.nan
   excess=squash(np.where(ok,residual,np.nan));show=np.hstack([squash(c),squash(z),excess])
   pack('flowPlate'+str(i),jpg(show));cv2.imwrite('continuum/jet%d.jpg'%r.MHO,show)
  if not np.isfinite(r.pa) or good.mean()<.35:continue
  e=np.maximum(residual-np.median(residual[good]),0);e=np.minimum(e,np.percentile(e[good],99))
  for deg in np.arange(0,180,5):
   v=np.deg2rad(deg+r.pa);f=np.abs(x*np.cos(v)-y*np.sin(v))<1.15
   sig.append([r.MHO,amp,deg,np.mean(e[f&good]),np.sum(f&good)])
s=pd.DataFrame(sig,columns=['MHO','multiplier','turn','excess','pixels'])
for (k,m),g in s.groupby(['MHO','multiplier']):
 idx=j.MHO==k;v=g.excess.iloc[0];mkey=str(round(m*10))
 j.loc[idx,'rank'+mkey]=(g.excess<v).mean()
 j.loc[idx,'ratio'+mkey]=v/np.median(g.excess)
save('jet_angles',s);save('jet_contrast',j);pack('jetInfo',compact(j,7))
print(j[['MHO','coverage','near_seq','near_arcsec','p99','ratio8','ratio10','ratio12','rank10']].round(2).to_string(index=False))
print(j.filter(regex='ratio').median(),j.filter(regex='ratio').gt(1).all(axis=1).sum())
