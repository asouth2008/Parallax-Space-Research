from beammotion import center,prep,mono,X,Y,r
from skynodes import *
from scipy.interpolate import CubicSpline
C=Path('continuum')
b=pd.read_csv(R/'field_motion.csv',dtype={'source_id':str})
targets=[221,111]
wanted={int(x.label):i for i,x in b[b.label.isin(targets)].iterrows()}
def stamps(q0,w,src):
 u=np.linspace(0,100,6)
 def expand(Z):return CubicSpline(u,CubicSpline(u,Z,axis=2)(np.arange(101)),axis=1)(np.arange(101))
 def batch(q):
  xx=np.broadcast_to((50-u)*.04,(6,6))
  a=q.ra.values[:,None,None]+xx[None]/np.cos(np.deg2rad(q.dec.values[:,None,None]))/3600
  d=q.dec.values[:,None,None]+xx.T[None]/3600
  x,y=w(a,d)
  return sample(src,expand(x),expand(y))
 return np.concatenate([batch(q0.iloc[i:i+60]) for i in range(0,len(q0),60)])
def stats(v):
 e,n,c,_,_=center(v)
 if not np.isfinite(e+n): return [np.nan]*7
 bg=np.nanmedian(v[(r>29)&(r<46)])
 dist=np.hypot(X+e/40,Y+n/40)
 return [e,n,c]+[np.sum(v[dist<=s]-bg) for s in (4,7,10,15)]
def repeat():
 imgs=[];photos=[];tracks={};sets=np.load(C/'hunt.npz')
 paths=sorted(C.glob('*f115w.sci'))+sorted(C.glob('jw05893*f356w.sci'))+sorted(C.glob('r01049*158_coadd.asdf'))+list(U.glob('*158_coadd.asdf'))
 assert len(paths)==9,paths
 for i,p in enumerate(paths):
  if p.suffix=='.sci':
   with fits.open(p) as f:
    h=f[0].header;band=h['FILTER'];date=h['DATE-OBS'];assert f[1].header['BUNIT']=='MJy/sr'
    w=WCS(f[1].header)
    z=stamps(b,lambda a,d:w.all_world2pix(a,d,0),f[1].data)
  else:
   band='F158';date=manifest[manifest.name.eq(p.name.replace('coadd.asdf','cat.parquet'))].iloc[0].time[:10]
   if i==8:z=sets['F158']
   else:
    with asdf.open(p) as f:
     vv=f['roman'];w=vv['meta']['wcs'];src=np.array(vv['data']).copy()
     src[np.asarray(vv['weight'])<=0]=np.nan
     z=stamps(b,lambda a,d:w.invert(a,d,with_bounding_box=False),src)
  out=pd.DataFrame([stats(v) for v in z],columns='e n contrast f4 f7 f10 f15'.split())
  out['coverage']=np.isfinite(z).mean((1,2));out['label']=b.label;out['frame']=i
  print(i,p.name,out.contrast.gt(6).sum(),out.loc[list(wanted.values())].round(2).to_string(index=False),flush=True)
  photos.append(out);imgs.append(dict(frame=i,product=p.name,band=band,date=date,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),url=Path(str(p)+'.url').read_text()))
  for l,j in wanted.items():tracks[str(l)+'_'+str(i)]=z[j]
 save('repeat_frames',pd.DataFrame(imgs));save('repeat_pixels',pd.concat(photos));np.savez(C/'targets10.npz',**tracks)
if __name__=='__main__':repeat()
