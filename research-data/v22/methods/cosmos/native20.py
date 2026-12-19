from skynodes import *
V=Path('vault20')
def native():
 n=np.load(V/'native.npz');m=pd.read_csv(V/'locations.csv');s=pd.read_csv(R/'cloud_stars.csv').set_index('id')
 x,y=np.meshgrid(np.arange(-6,7),np.arange(-6,7));rows=[]
 for r in m.itertuples():
  z=n[r.key+'_'+str(r.id)]
  X=x+round(r.x)-r.x;Y=y+round(r.y)-r.y;D=np.hypot(X,Y)
  good=np.isfinite(z);sky=(D>3)&(D<5.4)&good
  if not good[D<=2.55].all() or sum(sky.ravel())<43:continue
  bg=np.nanmedian(z[sky]);noise=max(1.4826*np.median(abs(z[sky]-bg)),.15)
  flux=np.nan_to_num(z-bg)
  # Recenter within one pixel, avoiding a move toward a nearby bright star.
  a=b=0
  for _ in range(4):
   w=flux.clip(0)*np.exp(-((X-a)**2+(Y-b)**2)/1.8)
   a,b=(X*w).sum()/w.sum(),(Y*w).sum()/w.sum()
  u=np.hypot(X-a,Y-b)
  if np.hypot(a,b)>.45:continue
  aperture=lambda d,h:(flux*(h+.5-d).clip(0,1)).sum()
  f=aperture(u,1.95)
  if f<45*noise:continue
  rows.append([r.id,r.key,int(r.key[-3:]),int(r.key[8:10]) if 'wfi' in r.key else 2,a,b,noise,aperture(D,1.45),aperture(u,1.45),f])
 a=pd.DataFrame(rows,columns='id key band chip dx dy noise fixed center wide'.split())
 save('wfi_native',a)
 b=[]
 for band in [184,213]:
  for chip in [10,11]:
   q=a[a.band==band].set_index('id');p=q[q.chip==chip].join(q[q.chip==2],rsuffix='_late',how='inner')
   xy=s.loc[p.index,['x','y']].values;j=cKDTree(xy).query(xy,k=41)[1][:,1:]
   g=[]
   for k in ['fixed','center','wide']:
    r=-2.5*np.log10(p[k+'_late'].values/p[k].values)
    g.append(r-np.nanmedian(r[j],axis=1))
   u=np.median(g,axis=0);mad=1.4826*np.median(abs(u[j]-np.median(u[j],axis=1)[:,None]),axis=1)
   for id,y,f,c,h,v in zip(p.index,u,*g,mad):b.append([id,band,chip,len(p),y,f,c,h,v,100*(10**(-.4*y)-1)])
 d=pd.DataFrame(b,columns='id band chip sample mag fixed center wide scatter percent'.split());save('wfi_trends',d)
 print(d[d.id.isin([184,452,688,174,309])].round(4).to_string(index=False))
 b=d.pivot(index='id',columns=['band','chip'],values='mag').dropna();print(len(b),b[(b.min(axis=1)>.1)|(b.max(axis=1)<-.1)])
 c=json.load(open('assets/repeat20'));c['native']=compact(d,6)
 cat=pd.read_csv(R/'cloud_catalogs.csv');c['xyz']=compact(cat[(cat.survey=='vvv')&cat.id.isin(a.id)][['id','ra','dec','separation_as']],7)
 pack('repeat20',c)
if __name__=='__main__':native()
