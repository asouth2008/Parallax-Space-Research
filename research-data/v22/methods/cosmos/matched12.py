from frame12 import *
from colors11 import rr,x,y,analyze
from scipy.ndimage import shift
from scipy.signal import fftconvolve
from functools import reduce
pairs=pd.read_csv(R/'sight_pairs.csv').query('angle<2')
bb=['F115W','F150W','F277W','F444W']
def build():
 ref=pd.concat([pd.read_csv(R/'beam_frames.csv'),pd.read_csv(R/'mosaic_frames.csv').rename(columns={'name':'product'})]).set_index('product')
 frames=[];result={}
 for band in bb:
  # Same sky grid in all four filters. Cache only the ten pairs and reference stars.
  paths=sorted(C.glob('jw01727*'+band.lower()+'.sci'))
  V=np.full((len(b),81,81),np.nan,np.float32);cov=np.zeros(len(b));ids=np.full(len(b),-1)
  for p in paths:
   key='cuts'+p.stem;pc=C/(key+'.npy')
   if not pc.exists():
    with fits.open(p) as f:
     assert f[1].header['BUNIT']=='MJy/sr'
     w=WCS(f[1].header);Z=stamps(b,lambda a,d:w.all_world2pix(a,d,0),np.array(f[1].data,dtype=np.float32))
    np.save(pc,Z)
   Z=np.load(pc)
   src=ref.loc[p.name];sha=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
   assert src.sha256==sha,(p,src.sha256,sha)
   c=np.isfinite(Z).mean((1,2));idx=c>cov;V[idx]=Z[idx];cov[idx]=c[idx];ids[idx]=len(frames)
   frames.append(dict(product=p.name,band=band,date=src.date,sha256=sha,url=src.url))
  result[band]=V,ids
  print(band,len(frames),np.sum(cov>.99),flush=True)
 return result,pd.DataFrame(frames)
def psf(V,key,ids):
 keep=[];audit=[]
 for i in range(470,len(b)):
  v=V[i].copy()
  if not np.all(np.isfinite(v[rr<1.5])):continue
  bg=v[(rr>.9)&(rr<1.5)];v-=np.median(bg)
  noise=np.median(abs(bg-np.median(bg)))*1.4826
  I,J=np.unravel_index(np.argmax(np.where(rr<.42,v,-np.inf)),v.shape)
  peak=v[I,J];sn=peak/noise
  if not peak>0:continue
  m=np.where((np.hypot(x-x[I,J],y-y[I,J])<.16),np.maximum(v,0),0)
  cx=(m*x).sum()/m.sum()/.05;cy=(m*y).sum()/m.sum()/.05
  z=shift(np.nan_to_num(v),(-cy,-cx),order=1)
  q0=np.sum(np.maximum(z[rr<=.14],0))/np.sum(np.maximum(z[rr<=.44],0))
  ok=sn>35 and q0>.48 and np.hypot(cx,cy)<7.5
  audit.append(dict(name=b.name[i],band=key,frame=ids[i],peak_local=sn,x_pix=cx,y_pix=cy,concentration=q0,used=ok))
  if ok:keep.append(z[32:49,32:49]/np.sum(z[rr<=.4]))
 print(key,'stars',len(keep),flush=True)
 assert len(keep)>=3
 def stack(z):
  k=np.median(z,axis=0);k=np.where(rr[32:49,32:49]<=.39,np.maximum(k,0),0);return k/k.sum()
 return [stack(keep),stack(keep[::2]),stack(keep[1::2])],audit
def display(v):
 v=v.copy();bg=v[(rr>1.1)&(rr<1.9)];v-=np.nanmedian(bg)
 high=np.nanpercentile(v[rr<1.65],99.9)
 if not high>0:return np.zeros(v.shape,np.uint8)
 return np.uint8(255*np.arcsinh(np.nan_to_num(np.clip(v/high,0,1))*15)/np.arcsinh(15))
def run():
 data,frames=build()
 stars=[];kern={};out=[];images={};sample=[]
 for k,(v,ids) in data.items():
  kern[k],a=psf(v,k,ids);stars.extend(a)
 # Use all three other band responses to put each Webb band on the same effective PSF.
 for i,r in pairs.iterrows():
  seq=[]
  for key in [*bb,'R370','R374','R411','R413','R410','R412']:
   if key.startswith('R'):
    if key in ('R413','R412'):
     V=np.load(C/('F158.npz' if key=='R413' else 'F106.npz'))['V']
    else:V=np.load(C/(key+'.npy'),mmap_mode='r')
    ids={r.i:int(key[1:]),r.j:int(key[1:])}
   else:V,ids=data[key]
   base=V[[r.i,r.j]].astype(float)
   seq.append(display(base[0]))
   for method,n in [('native',-1),('matched',0),('even',1),('odd',2)]:
    if key.startswith('R') and n>=0:continue
    z=base
    if n>=0:
     kernel=reduce(lambda a,b:fftconvolve(a,b),[kern[k][n] for k in bb if k!=key])
     z=np.array([fftconvolve(np.nan_to_num(v),kernel,'same') for v in base])
     z[~np.isfinite(base).all((1,2))]=np.nan
    for rad in [.25,.4]:
     d=analyze(z,rad)
     a,bk=d['center_minus_ring'];s,t=d['contrast']
     out.append(dict(pair=i,front=r.front,back=r.back,band=key,front_frame=ids[r.i],back_frame=ids[r.j],method=method,radius=rad,front_signal=a,back_signal=bk,front_contrast=s,back_contrast=t,ratio=bk/a if a>0 and bk>0 else np.nan))
  images[str(i)]=jpg(np.hstack(seq));sample.append(np.hstack(seq))
 t=pd.DataFrame(out);print(t.query('pair==5 and radius==.25').pivot(index='band',columns='method',values='ratio').round(3))
 print(t.query('radius==.25 and method=="matched"').pivot(index='pair',columns='band',values='ratio').round(2))
 cv2.imwrite('/tmp/p12.png',np.vstack(sample))
 save('matched_pairs',t);save('matched_frames',frames);save('response_stars',pd.DataFrame(stars))
 pack('pairStack',dict(images=images,rows=compact(t,6),frames=compact(frames),stars=[int(sum(a['used'] for a in stars if a['band']==k)) for k in bb]))
if __name__=='__main__':run()
