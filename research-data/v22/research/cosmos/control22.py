from skynodes import *
from scipy.ndimage import gaussian_filter
D=Path('vault22')
def check():
 t=pd.read_csv(R/'shock_ring.csv');t=t[t.blur<1];p=[]
 Y,X=np.mgrid[:221,:221]
 for b,g in t.groupby('band'):
  for r,f in zip(g.itertuples(),sorted(D.glob('jw0*clear-f'+str(b)+'w*.npy'))):
   z=np.load(f).astype(float)
   for j,(i,h) in enumerate([(182,30),(51,143),(181,150)]):
    a=np.where((X-i)**2+(Y-h)**2<8**2,z,-np.inf);y,x=np.unravel_index(np.argmax(a),a.shape)
    for _ in range(4):
     d=np.hypot(X-x,Y-y);bg=np.median(z[(d>11)&(d<16)]);w=np.where(d<7,(z-bg).clip(0),0);x,y=(w*X).sum()/w.sum(),(w*Y).sum()/w.sum()
    sigma=np.sqrt((w*d*d).sum()/w.sum()/2)
    p.append([b,r.visit,j,x,y,sigma,((z-bg)*(d<8)).sum(),((z-bg)*(d<11)).sum()])
 a=pd.DataFrame(p,columns='band visit star x y sigma small large'.split());save('shock_controls',a);q=[]
 for b,g in t.groupby('band'):
  s=a[a.band==b];w=s.pivot(index='visit',columns='star',values='sigma').median(axis=1)
  for k in ['small','large']:
   v=s.pivot(index='visit',columns='star',values=k);d=v/v.loc[0]
   for r,f in zip(g.itertuples(),sorted(D.glob('jw0*clear-f'+str(b)+'w*.npy'))):
    z=np.load(f).astype(float);av=np.sqrt(max(0,w.max()**2-w.loc[r.visit]**2));z=gaussian_filter(z,av)
    u=g.iloc[0];dx,dy=X-r.x,Y-r.y;csi=np.cos(u.pa);sn=np.sin(u.pa)
    m=np.hypot((csi*dx+sn*dy)/u.a,(csi*dy-sn*dx)/u.b)
    mask=abs(m-1)<.32;bg=np.median(z[(m>1.47)&(m<1.67)]);v0=(z[mask]-bg).sum()
    if r.visit==0:start=v0
    ratio=v0/start;controls=d.loc[r.visit].values
    q.append([b,k,r.visit,w.loc[r.visit],av,*controls,ratio,ratio/np.median(controls)])
 o=pd.DataFrame(q,columns='band aperture visit width blur s1 s2 s3 ratio adjusted'.split());save('shock_scale',o);print(o.round(3).to_string(index=False))
 m=json.loads(Path('assets/ring22').read_text());m['scale']=compact(o);pack('ring22',m)
if __name__=='__main__':check()
