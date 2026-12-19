from colors11 import *
from scipy.ndimage import binary_dilation
def test():
 a=np.load('vault12/native.npz')
 bad=np.unpackbits(a['negative'],axis=-1).any(0)
 p=P/manifest.name[410].replace('cat.parquet','coadd.asdf')
 with asdf.open(p) as f:
  w=f['roman']['meta']['wcs']
  g=[stamps(sky,lambda a,d:w.invert(a,d,with_bounding_box=False),(binary_dilation(bad,iterations=i) if i else bad).astype(np.float32))>0 for i in [0,1,2]]
 ys=[]
 for col,i in [('F106',410),('F158',411)]:
  v=np.load(C/('R%d.npy'%i))[:470]
  w=np.load(C/(col+'.npz'))['V']
  for r in [.25,.40]:
   A=rr<=r
   bgs=[np.mean(z[:,A],axis=1)-analyze(z,r)['center_minus_ring'] for z in [v,w]]
   for step,h in enumerate([np.zeros_like(g[0]),*g]):
    t=q[['name']].copy()
    t['band']=col;t['radius']=r;t['growth']=step-1;t['removed']=np.mean(h[:,A],axis=1)
    t['a']=np.nanmean(np.where(h[:,A],np.nan,v[:,A]),axis=1)-bgs[0]
    t['b']=np.nanmean(np.where(h[:,A],np.nan,w[:,A]),axis=1)-bgs[1]
    t['delta']=t.b-t.a;t['ratio']=np.where((t.a>0)&(t.b>0),t.b/t.a,np.nan)
    ys.append(t)
 t=pd.concat(ys)
 save('repeat_mask',t)
 print(t.query('name=="COSMOS 388757"').round(4).to_string(index=False))
 print(t.query('growth==0 and band=="F158" and removed>0').groupby('radius').size())
 print(t.query('growth==0 and band=="F158" and radius==.25 and removed>0').round(3).head(10))
 mask=g[2][128];native=a['fields'][:,0]
 u=np.load('vault12/local_sky.npz')['grids'][:,0]
 r=pd.read_csv(R/'repeat_control.csv')
 db=json.loads(Path('assets/pairStack').read_text())
 db['audit']=dict(target=compact(t.query('name=="COSMOS 388757"'),6),native=compact(r.query('name=="COSMOS 388757"'),6),plate=np.rint(1000*native[:,9:32,9:32]).astype(int).tolist(),cut=[m[128,28:53,28:53].astype(int).tolist() for m in g],pixels=np.rint(1000*u[:,28:53,28:53]).astype(int).tolist())
 pack('pairStack',db)
if __name__=='__main__':test()
