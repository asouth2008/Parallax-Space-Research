from skynodes import *
from fetch16 import V
def read(k):return pd.read_csv(R/(k+'.csv'))
def early():
 im=np.load(V/'early.npz');t=read('optical_stars');v=im['red06']
 i,j=np.mgrid[-11:12,-11:12];d=np.hypot(i,j)*.05
 bg=np.nanmedian(v[:,(d>=.3)&(d<.46)],axis=1)
 w=np.mean([np.hypot(i+l,j+m)*.05<.16 for l in [-.4,-.2,0,.2,.4] for m in [-.4,-.2,0,.2,.4]],axis=0)
 flux=((v[:,w>0]-bg[:,None])*w[w>0]).sum(axis=1)*.05**2
 a=t[['ra','dec','red_first','red_may21','red_may30']].copy()
 a['rank']=a.index+1;a['red_2012']=flux
 mask=(flux>.3)&(flux<40)&(a['rank']>10)
 for f in ['red_first','red_may21','red_may30']:
  z=a[f]/flux;a[f+'_vs12']=z/z[mask].median()
 print('2012',mask.sum(),a.iloc[0],flush=True)
 return a
def packstars():
 fs=read('single_frames');a=read('single_flux');b=read('single_test');old=read('earlier_flux')
 v=np.load(V/'frames.npz');q=np.load(V/'early.npz')
 clips=[]
 for i in range(10):
  imgs=[]
  for k in fs.id:
   z=v[k][i];J=v[k+'J'][i];c=v[k+'c'][i]
   y,x=np.mgrid[-72:73,-72:73]/144
   a1,b1=np.einsum('ij,jkl->ikl',np.linalg.inv(J),np.array([-x,-y]))
   im=map_coordinates(z,[13+c[1]+b1,13+c[0]+a1],order=1,cval=np.nan)
   imgs.append(im)
  row=[]
  for k,bn in enumerate(fs.band):
   high=np.nanpercentile(np.vstack([z for z,t in zip(imgs,fs.band) if t==bn]),99.93)
   row.append(jpg(np.uint8(255*np.arcsinh(np.nan_to_num(imgs[k]/high).clip(0,1)*12)/np.arcsinh(12))))
  clips.append(row)
 pack('exposures16',dict(images=clips,frames=compact(fs[['id','band','visit','seconds','utc']]),counts=compact(a[a['rank']<=10]),tests=compact(b[b['rank']<=10]),early=compact(old.head(10))))
def passes():
 t=read('flybys')
 n=read('near_motion');n=n[n.id.isin(set(t.a)|set(t.b))]
 k=['a','b','years','au','low','high','speed','now']+[p+x for p in ['delta','relative','origin','velocity'] for x in 'xyz']
 pack('pass16',dict(stars=compact(n[['id','name','host','ra','dec','d','radial_velocity','radial_velocity_error']]),fly=compact(t[k],8),test=compact(read('flyby_errors'),7)))
def crop():
 a=np.load(V/'frames.npz');b=np.load(V/'early.npz')
 np.savez_compressed(V/'small.npz',**{k:v[:10] for k,v in a.items()},**{k:v[:10] for k,v in b.items()})
if __name__=='__main__':
 save('earlier_flux',early());packstars();passes();crop()
