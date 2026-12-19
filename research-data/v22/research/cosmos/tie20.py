from cloud19 import *
import io
V=Path('vault20')
coords={'arches':(266.4604,-28.8222),'pistol':(266.56254,-28.83986),'sgrb':(266.84,-28.38)}
info=sorted([json.loads(f.read_text()) for f in V.glob('*.json')],key=lambda r:r['date'])
if (V/'frames.xz').exists():
 import lzma
 frames=dict(zip([r['key'] for r in info],np.frombuffer(lzma.decompress((V/'frames.xz').read_bytes()),'u1').reshape(4,-1).T.copy().view('<f4').reshape(-1,401,401),strict=True))
else:frames={r['key']:np.load(V/(r['key']+'.npy')) for r in info}
def subset():
 import lzma
 a=np.stack(list(frames.values())).astype('<f4').view('u1').reshape(-1,4).T.copy()
 (V/'frames.xz').write_bytes(lzma.compress(a.tobytes(),preset=3))
 p=pd.read_csv(V/'hosek.tsv',sep='\t',comment='#',low_memory=False);out=[]
 for n,pre in [('arches','A'),('pistol','Q')]:
  d=p[p.Name.str.match('^'+pre+'[0-9]+$',na=False)].copy()
  a,b=coords[n]
  for k in d:
   if k!='Name':d[k]=pd.to_numeric(d[k],errors='coerce')
  d['field']=n
  X=(d._RA-a)*3600*np.cos(np.radians(b));Y=(d._DE-b)*3600
  d['east']=d.dRA+np.median(X-d.dRA);d['north']=d.dDE+np.median(Y-d.dDE)
  print(n,len(d),np.nanstd(X-d.dRA),np.nanstd(Y-d.dDE),d.t0.median(),d.Pclust.max())
  out.append(d[(abs(X)<24)&(abs(Y)<24)])
 pd.concat(out).to_csv(V/'members.csv',index=False)
 (V/'hosek.sha').write_text(hashlib.sha256((V/'hosek.tsv').read_bytes()).hexdigest())
def stars(n):return pd.read_csv(V/'members.csv').query('field==@n').dropna(subset=['pmRA','pmDE','t0']).sort_values('F153M').reset_index(drop=True)
def project(t,year,scale):
 return np.c_[200-(t.east+.001*t.pmRA*(year-t.t0))/scale,200-(t.north+.001*t.pmDE*(year-t.t0))/scale]
def layers(n):
 t=stars(n);res=[];g={}
 for r in info:
  if r['field']!=n:continue
  k=r['key'];z=frames[k];year=Time(r['date']).jyear;isw=k.startswith('jw');scale=.049 if isw else .11
  pos=project(t,year,scale)
  train=pos[(t.recno%2==0)&(np.max(abs(pos-200),axis=1)<207)]
  q=peaks(z,np.nanmedian(z)*.94);M,N,sc=align(train,q,100)
  print(n,k,len(q),len(train),N,round(sc,3),M[:,2].round(2),flush=True)
  res.append([n,k,year,scale,len(q),len(train),N,sc,*M.ravel()])
  g[k]=(q,M,pos,year)
 return res,g
if __name__=='__main__':
 subset()
 for n in ['arches','pistol']:layers(n)
