from skynodes import *
from scipy.stats import spearmanr,rankdata
from scipy.ndimage import label
P=Path('vault14')
def wings():
 data=np.load(P/'native.npz');rows=[];refs=pd.read_csv(R/'sn_refs.csv');checks=[];t=pd.read_csv(R/'sn_inputs.csv')
 Y,X=np.mgrid[-40:41,-40:41]
 for k,o in t.iterrows():
  z=data['z'+str(k)];q=data['q'+str(k)]
  ok=np.isfinite(z)&(q==0)
  m=((q&2)>0)&(np.hypot(X,Y)<5)
  a,b=X[m].mean(),Y[m].mean()
  if not m.any():
   a,b=0,0
   for j in range(4):
    w=np.where((np.hypot(X-a,Y-b)<3.5)&ok,z,0)
    a,b=(X*w).sum()/w.sum(),(Y*w).sum()/w.sum()
  for center,(x,y) in enumerate([(a,b),(o.x-round(o.x),o.y-round(o.y))]):
   r=np.hypot(X-x,Y-y);bg=np.median(z[ok&(r>=21)&(r<29)])
   for lo in [5,7,9]:
    rr=np.array([np.hypot(X-x+i,Y-y+j) for i in np.arange(-.4,.5,.2) for j in np.arange(-.4,.5,.2)])
    w=((rr>=lo)&(rr<16)).mean(axis=0);inside=(w>0)&ok
    v=np.average(z[inside],weights=w[inside])-bg
    rows.append(dict(frame=k,band=o.band,visit=o.visit,center=['core','tns'][center],inner=lo,xoffset=x,yoffset=y,saturated=m.sum(),bg=bg,usable=w[inside].sum()/w.sum(),wing=v))
  if k%2:continue
  f,g=[refs.query('frame==@i').reset_index(drop=True) for i in [k,k+1]]
  A,B=[xy(h,55.4813,-47.228) for h in [f,g]]
  j,d,good=cross(A,B,.38);rat=g.sum_mjysr.values[j]/f.sum_mjysr.values
  for i in np.where(good)[0]:checks.append(dict(first=k,band=o.band,ra=f.ra[i],dec=f.dec[i],sep=d[i],ratio=rat[i]))
 a=pd.DataFrame(rows);b=pd.DataFrame(checks)
 out=[]
 for (band,ctr,r),s in a.groupby(['band','center','inner']):
  f=s[s.visit==1];g=s[s.visit==2];ref=b[b.band==band];rat=g.wing.values/f.wing.values
  out.append(dict(band=band,center=ctr,inner=r,early=f.wing.median(),late=g.wing.median(),ratio=g.wing.median()/f.wing.median(),low=g.wing.min()/f.wing.max(),high=g.wing.max()/f.wing.min(),min_fraction=s.usable.min(),controls=len(ref),ref50=ref.ratio.median(),ref16=ref.ratio.quantile(.16),ref84=ref.ratio.quantile(.84)))
 o=pd.DataFrame(out)
 print(o.round(3).to_string(index=False));print(a.query('center=="core" and inner==7').round(3).to_string(index=False))
 return {'sn_wings':a,'sn_checks':b,'sn_summary':o}
if __name__=='__main__':
 for k,a in wings().items():save(k,a)
def gas():
 d=pd.read_csv(R/'gas_catalog.csv')
 a=d.query("GAL_NAME=='NGC0628' and clean").reset_index(drop=True)
 t=pd.read_csv(R/'spiral_compare.csv')
 b=t[t.fwhm==1].reset_index(drop=True)
 sky=SkyCoord(a.RAJ2000,a.DECJ2000,unit='deg')
 peaks=SkyCoord(b.ra,b.dec,unit='deg')
 j,r,_=peaks.match_to_catalog_sky(sky);_,s,_=peaks.match_to_catalog_sky(sky,nthneighbor=2)
 m=pd.DataFrame(dict(peak=b.peak,source_id=a.SOURCE_ID.values[j],sep=r.arcsec,next_sep=s.arcsec))
 gaps=[]
 for shift in [0,4,7,10]:
  for ang in (range(0,360,15) if shift else [0]):
   _,sep,_=peaks.directional_offset_by(ang*np.pi/180,shift*np.pi/648000).match_to_catalog_sky(sky)
   for cut in [.6,1,1.5]:gaps.append(dict(offset=shift,pa=ang,cut=cut,n=int((sep.arcsec<=cut).sum())))
 g=pd.DataFrame(gaps);print(g.groupby(['offset','cut']).n.agg(['min','median','max']))
 res=[];rng=np.random.default_rng(1433)
 for f in [1,1.4]:
  data=t[(t.fwhm==f)&t.valid].merge(m,on='peak').merge(a,left_on='source_id',right_on='SOURCE_ID')
  for cut in [.6,1,1.5]:
   for sub in ['all','sf','unique_sf']:
    z=data[data.sep<=cut]
    if sub!='all':z=z[z.sf]
    if sub=='unique_sf':z=z[(z.next_sep>cut)&(~z.source_id.duplicated(keep=False))]
    for field in ['surface','logL','LOGU','AV','MET_SCAL']:
     for output in ['inR','fold']:
      h=z.replace([np.inf,-np.inf],np.nan).dropna(subset=[field,output])
      if len(h)<8:continue
      x=h[field].values;y=h[output].values
      rho=spearmanr(x,y).statistic
      ids=rng.integers(len(h),size=(1000,len(h)))
      rx,ry=[rankdata(arr[ids],axis=1)-(len(h)+1)/2 for arr in [x,y]]
      ci=np.nanpercentile(np.sum(rx*ry,1)/np.sqrt(np.sum(rx*rx,1)*np.sum(ry*ry,1)),[2.5,97.5])
      res.append(dict(fwhm=f,cut=cut,subset=sub,field=field,output=output,n=len(h),rho=rho,lo=ci[0],hi=ci[1],low=np.median(y[x<=np.quantile(x,.25)]),high=np.median(y[x>=np.quantile(x,.75)])))
 res=pd.DataFrame(res)
 print(res.query("cut==1 and subset=='unique_sf' and output=='inR'").round(3).to_string(index=False))
 print(res.query("field=='surface' and output=='fold' and subset=='unique_sf'").round(3).to_string(index=False))
 print(d.groupby('GAL_NAME')[['clean','sf']].sum())
 return {'gas_match':m,'gas_shifts':g,'gas_test':res}
if __name__=='__main__':
 for k,a in gas().items():save(k,a)
