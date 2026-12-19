from testps18 import *
import transits18
from functools import lru_cache
@lru_cache(None)
def weights(n,size):
 s,e=np.mgrid[-80:81,-80:81]*.1
 x,y=(.86,2.55) if n==66 else (-3.214,-1.515)
 a=np.arange(36)*np.pi/18
 ww=[]
 for k in a:
  r=np.hypot(e+x*np.cos(k)-y*np.sin(k),s+x*np.sin(k)+y*np.cos(k))
  i=r<=size;j=(r>size+.15)&(r<size+.55)
  ww.append(i/i.sum()-j/j.sum())
 return np.asarray(ww)
def analyze():
 rows=[];d={};meta=[]
 for n in [66,67]:
  for i in 'grizy':
   k=f'ps{n}{i}.fits'
   for width in [3.5,2.8,4.2]:
    a,t=maps(n,i,width);r=a-a[::-1,::-1]
    for size in [.55,.4,.7]:
     q=(weights(n,size)*r).sum(axis=(1,2))
     for j,score in enumerate(q):rows.append(dict(host=f'Kepler-{n}',band=i,width=width,size=size,rotation=j*10,score=score,rank=1+sum(q>score)))
     if width==3.5 and size==.55:
      meta.append(dict(host=f'Kepler-{n}',band=i,mjd=t,url=(V/(k+'.url')).read_text(),digest=hashlib.sha256((V/k).read_bytes()).hexdigest()))
      v=np.arcsinh(a/max(np.nanmedian(abs(a)),1))
      z=np.uint8(255*np.nan_to_num(((v+2)/(v.max()+2)).clip(0,1)))
      u=np.uint8(255*np.nan_to_num((r/(4*np.max(abs(q)))+.5).clip(0,1)))
      d[str(n)+i]=[jpg(z),jpg(u)]
 return pd.DataFrame(rows),pd.DataFrame(meta),d
def build():
 d,m,photos=analyze();save('ps_ring_checks',d);save('ps_inputs',m)
 a=d[d.rotation==0].copy()
 print(a.groupby(['host','band']).apply(lambda t: (t['rank'].iloc[0],sum(t['rank']==1),sum(t.score>0))))
 t,s,images=transits18.solve()
 pack('hosts18',dict(photos=photos,images=images,tests=compact(t),summary=compact(s),angles=compact(d[(d.width==3.5)&(d['size']==.55)]),trial=compact(a)))
if __name__=='__main__':build()
