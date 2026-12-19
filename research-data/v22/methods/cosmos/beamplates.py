from skynodes import *
from scipy.ndimage import gaussian_filter,maximum_filter
C=Path('continuum')
def index():
 q=pd.read_csv('records/cosmos_depth.csv')[['name','w_ra','w_dec','z','Id_COSMOS25','kpc_arcsec','time','dates']].rename(columns=dict(w_ra='ra',w_dec='dec'))
 g=pd.read_csv(C/'gcos.csv',dtype={'source_id':str})
 g=g[(abs(g.ra-150.09344)<.0377)&(abs(g.dec-2.20572)<.0377)&g.pmra.notna()].copy()
 g['pm']=np.hypot(g.pmra,g.pmdec);g['name']='Gaia '+g.source_id
 g['ra16']=g.ra;g['dec16']=g.dec
 g.ra+=(2026.932-2016)*g.pmra/3.6e6/np.cos(np.deg2rad(g.dec));g.dec+=(2026.932-2016)*g.pmdec/3.6e6
 q=pd.concat([q,g.sort_values('pm',ascending=False)],ignore_index=True)
 return q
def sci(p,band,a,d):
 with fits.open(p,memmap=True) as f:
  assert f[1].header['BUNIT']=='MJy/sr'
  sw=WCS(f[1].header);x,y=sw.all_world2pix(a,d,0)
  data=f[1].data
  out=sample(data,x,y)
  return out,f[0].header['DATE-OBS']
def cut(q,tag='beam'):
 # Orient each stamp locally north up. Evaluate WCS on a coarse grid of control points.
 from scipy.interpolate import RectBivariateSpline
 n=101;u=np.linspace(0,n-1,6)
 T=RectBivariateSpline(u,u,np.zeros((6,6)))
 xy0=(50-u)*.04
 a=q.ra.values[:,None,None]+np.broadcast_to(xy0,(6,6))[None]/np.cos(np.deg2rad(q.dec.values[:,None,None]))/3600
 d=q.dec.values[:,None,None]+np.broadcast_to(xy0,(6,6)).T[None]/3600
 from scipy.interpolate import CubicSpline
 def expand(X):return CubicSpline(u,CubicSpline(u,X,axis=2)(np.arange(n)),axis=1)(np.arange(n))
 products=[];cube={};meta=q.copy()
 for k,paths in dict(F150W=sorted(C.glob('*f150w.sci')),F277W=sorted(C.glob('*f277w.sci')),F106=list(C.glob('*106_coadd.asdf')),F158=list(U.glob('*158_coadd.asdf'))).items():
  assert len(paths)==(6 if k.endswith('W') else 1),(k,paths)
  table=np.full((len(q),n,n),np.nan,'f');winner=np.zeros(len(q));obs=np.full(len(q),-1)
  for p in paths:
   print(p,flush=True)
   if p.suffix=='.sci':
    with fits.open(p,memmap=True) as f:
     h=f[0].header;assert h['FILTER']==k and f[1].header['BUNIT']=='MJy/sr'
     sw=WCS(f[1].header);x,y=sw.all_world2pix(a,d,0)
     z=sample(f[1].data,expand(x),expand(y));date=h['DATE-OBS'];exp=float(h.get('EFFEXPTM',np.nan))
   else:
    with asdf.open(p) as f:
     v=f['roman'];x,y=v['meta']['wcs'].invert(a,d,with_bounding_box=False)
     data=np.asarray(v['data']).copy();data[np.asarray(v['weight'])<=0]=np.nan
     z=sample(data,expand(x),expand(y));date='2026-12-07';exp=np.nan
   cov=np.isfinite(z).mean((1,2));take=cov>winner
   winner[take]=cov[take];table[take]=z[take];obs[take]=len(products)
   products.append(dict(frame=len(products),band=k,date=date,exp_s=exp,product=p.name,url=Path(str(p)+'.url').read_text(),sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),scope='primary and SCI HDUs' if p.suffix=='.sci' else 'complete ASDF'))
  meta[k+'_frame']=np.where(obs<0,np.nan,obs);meta[k+'_coverage']=winner;cube[k]=table
 np.savez(C/(tag+'.npz'),**cube)
 save(tag+'_sources',meta);save(tag+'_frames',pd.DataFrame(products))
if __name__=='__main__':cut(index())
