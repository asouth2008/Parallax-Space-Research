from skynodes import *
from recover11 import P,roman11
from scipy.interpolate import CubicSpline
C=Path('continuum')
q=pd.read_csv(R/'cosmos_depth.csv')
sky=q[['w_ra','w_dec']].rename(columns={'w_ra':'ra','w_dec':'dec'})
def stamps(q0,w,src):
 u=np.linspace(0,80,6)
 def expand(Z):return CubicSpline(u,CubicSpline(u,Z,axis=2)(np.arange(81)),axis=1)(np.arange(81))
 def batch(q):
  xx=np.broadcast_to((40-u)*.05,(6,6))
  a=q.ra.values[:,None,None]+xx[None]/np.cos(np.deg2rad(q.dec.values[:,None,None]))/3600
  d=q.dec.values[:,None,None]+xx.T[None]/3600
  x,y=w(a,d)
  return sample(src,expand(x),expand(y))
 return np.concatenate([batch(q0.iloc[i:i+60]) for i in range(0,len(q0),60)])
def frames():
 imgs={};prov=[]
 def add(p,url,band,day,z):
  cov=np.isfinite(z).mean((1,2))
  print(p.name,(cov>.95).sum(),(cov[:12]>.95).astype(int),flush=True)
  idx=len(prov);prov.append(dict(frame=idx,name=p.name,band=band,date=day,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),url=url))
  key=band+('_'+day if band=='F062' else '')
  if key not in imgs:imgs[key]=[np.full(len(q),-1),np.full_like(z,np.nan),np.zeros(len(q))]
  ix,V,c=imgs[key];ok=cov>c
  ix[ok]=idx;V[ok]=z[ok];c[ok]=cov[ok]
 for url,name in roman11():
  p=P/name
  with asdf.open(p) as f:
   v=f['roman'];w=v['meta']['wcs'];src=np.array(v['data']).copy();src[np.asarray(v['weight'])<=0]=np.nan
   z=stamps(sky,lambda a,d:w.invert(a,d,with_bounding_box=False),src)
   l=manifest[manifest.name.eq(name.replace('coadd.asdf','cat.parquet'))].iloc[0]
   add(p,url,l.band,l.time[:10],z)
 for p in sorted(C.glob('jw01727*.sci')):
  if not ('f115w' in p.name or 'f444w' in p.name):continue
  with fits.open(p) as f:
   w=WCS(f[1].header)
   z=stamps(sky,lambda a,d:w.all_world2pix(a,d,0),np.array(f[1].data,dtype=np.float32))
   add(p,Path(str(p)+'.url').read_text(),f[0].header['FILTER'],f[0].header['DATE-OBS'],z)
 print(imgs.keys())
 for k,(ix,V,c) in imgs.items():np.savez(C/(k+'.npz'),ix=ix,V=V,c=c)
 save('mosaic_frames',pd.DataFrame(prov))
if __name__=='__main__':frames()
