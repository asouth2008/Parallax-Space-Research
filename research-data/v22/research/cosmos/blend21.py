from skynodes import *
from scipy.stats import binned_statistic_2d
from scipy.ndimage import gaussian_filter
D=Path('vault21')
def blend():
 t=pd.read_csv(R/'wfi_native.csv').merge(pd.read_csv('vault20/locations.csv'),on=['key','id'])
 loc=pd.read_csv(R/'cloud_stars.csv').set_index('id')
 q=pd.read_csv(D/'companions.csv');v=q[q.distance<.45][['east','north']].median().values
 stamps=np.load('vault20/native.npz');fits=[];checks=[]
 for key,b in t.groupby('key'):
  ids=b.id.values;ref=loc.loc[ids,['x','y']].values
  J=np.linalg.lstsq(np.c_[ref,np.ones(len(b))],b[['x','y']].values,rcond=None)[0][:2]
  vx,vy=(-v/.11)@J
  z=np.array([stamps[key+'_'+str(i)] for i in ids],float)
  y,x=np.mgrid[-6:7,-6:7];x=x[None]+(b.x.round()-b.x-b.dx).values[:,None,None];y=y[None]+(b.y.round()-b.y-b.dy).values[:,None,None];d=np.hypot(x,y)
  def template(which):
   bg=np.nanmedian(np.where((d>3)&(d<5.4),z,np.nan),axis=(1,2));f=(z-bg[:,None,None])/b.wide.values[:,None,None]
   good=(which&(ids!=452))[:,None,None]&np.isfinite(f)
   E=np.arange(-5.625,5.75,.25);a=binned_statistic_2d(y[good],x[good],f[good],statistic='median',bins=(E,E))[0]
   a=gaussian_filter(np.nan_to_num(a),.65)/np.maximum(.01,gaussian_filter(np.isfinite(a).astype(float),.65))
   return lambda x,y:map_coordinates(a,[22+4*y,22+4*x],order=3,cval=0)
  for parity in [0,1]:
   model=template(ids%2!=parity)
   for i in np.where(ids%2==parity)[0]:
    use=(d[i]<4.35)&np.isfinite(z[i]);X,Y,Z=x[i][use],y[i][use],z[i][use]
    m=model(X,Y);comp=model(X-vx,Y-vy)
    dx=model(X-.05,Y)-model(X+.05,Y);dy=model(X,Y-.05)-model(X,Y+.05)
    vals=[]
    for method,M in enumerate([[m,X*0+1],[m,comp,X*0+1],[m,comp,dx,dy,X*0+1,X,Y]]):
     M=np.array(M).T;w=np.exp(-.5*(X**2+Y**2)/2.8**2)
     for it in range(4):
      beta=np.linalg.lstsq(M*w[:,None],Z*w,rcond=None)[0]
      res=Z-M@beta;scale=max(b.noise.iloc[i],np.median(abs(res))*1.4826)
      w=np.minimum(1.,2.5*scale/np.maximum(abs(res),.01))
     vals.append(beta[0])
    fits.append([ids[i],key,b.band.iloc[i],b.chip.iloc[i],vx,vy,*vals,beta[1],np.median(abs(res))])
 a=pd.DataFrame(fits,columns='id key band chip vx vy single dual plane neighbor mad'.split())
 save('blend_fits',a)
 for band in [184,213]:
  b=a[a.band==band].set_index('id')
  for k,l in [(10,2),(11,2),(10,11)]:
   u=b[b.chip==k].join(b[b.chip==l],rsuffix='_l',how='inner')
   idx=cKDTree(loc.loc[u.index,['x','y']].values).query(loc.loc[[452],['x','y']].values,k=41)[1][0,1:]
   for method in ['single','dual','plane']:
    raw=-2.5*np.log10(u[method+'_l']/u[method]);control=raw.iloc[idx]
    dm=raw.loc[452]-control.median()
    checks.append([band,k,l,method,dm,100*(10**(-.4*dm)-1),control.count(),1.4826*(control-control.median()).abs().median()])
 c=pd.DataFrame(checks,columns='band early late method delta_mag percent n scatter'.split())
 print(a[a.id==452].round(4).to_string(index=False));print(c.round(4).to_string(index=False));save('blend_checks',c)
 t=pd.read_csv(D/'receipts.csv');s=[]
 from brick21 import img
 for r in t.itertuples():
  z=np.load(D/(r.layer+'.npy'))
  y,x=np.mgrid[:len(z),:len(z)];d=np.hypot(x-r.x,y-r.y)*r.step
  flux=np.sum((z-np.median(z[(d>.31)&(d<.49)]))*np.clip((.14-d)/r.step+.5,0,1))
  expected=pd.read_csv(R/'cloud_native.csv').query('id==452 and arcsec==0.14 and layer==@r.layer').flux.iloc[0]
  assert abs(flux/expected-1)<.0001
  s.append([r.layer,img(z)])
 pack('blend21',dict(images=dict(s),est=compact(c),fits=compact(a[a.id==452]),peaks=compact(q[q.distance<.45])))
if __name__=='__main__':blend()
