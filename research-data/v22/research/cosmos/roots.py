from ray import *
from scipy.optimize import root,linear_sum_assignment
from scipy.spatial.distance import cdist
out=[];allr=[];summary=[]
A=((1+zL)*cos.angular_diameter_distance(zL)/c).to_value(u.day)*u.arcsec.to(u.rad)**2
rs=pd.read_csv('lens/rays.csv',dtype={'image':str})
for team in ('glafic','extra','cats'):
 H=fits.getheader(fil(team,'x-arcsec-deflect'));W=WCS(H).celestial
 pixscale=abs(W.pixel_scale_matrix[0,0]*3600)
 data=[fits.getdata(fil(team,q+'-arcsec-deflect'),memmap=True) for q in 'xy']
 if team!='cats':psi=fits.getdata(fil(team,'psi'),memmap=True)
 center=W.wcs.crpix-1
 def bilinear(a,q):
  xx,yy=((q/pixscale)+center).T;i=xx.astype(int);j=yy.astype(int)
  dx=xx-i;dy=yy-j
  return (1-dy)*(a[j,i]*(1-dx)+a[j,i+1]*dx)+dy*(a[j+1,i]*(1-dx)+a[j+1,i+1]*dx)
 def de(q):return np.stack([bilinear(v,q) for v in data],axis=-1)
 def integral(x,y):
  t=np.linspace(0.,1.,max(1001,int(np.linalg.norm(y-x)/pixscale*4)))
  return np.trapezoid(de(x+t[:,None]*(y-x))@(y-x),t)
 for fam,g in rs.groupby('family'):
  f=factor(g.z.iloc[0]);P=(W.all_world2pix(g[['ra','dec']].values,0)-center)*pixscale
  B=P-f*de(P)
  for method in (['all','pair'] if fam==39 else ['all']):
   b=B[:2].mean(0) if method=='pair' else B.mean(0)
   def eq(q):return q-f*de(q)-b
   def jac(q):
    e=np.eye(2)*.001
    return ((eq(q+e)-eq(q-e))/.002).T
   cand=[]
   # Search image plane within 2 arcsec using sign changes on both source coordinates.
   for q in P:
    v=np.linspace(-2,2,81);X,Y=np.meshgrid(v,v);Q=np.c_[X.ravel(),Y.ravel()]+q
    R=eq(Q).reshape(81,81,2);corn=np.stack([R[:-1,:-1],R[1:,:-1],R[:-1,1:],R[1:,1:]])
    ok=((corn.max(0)>=0)&(corn.min(0)<=0)).all(2)
    j,i=np.where(ok)
    for start in np.vstack([q,np.c_[v[i],v[j]]+q+.025]):
     def local(y):
      if np.linalg.norm(y-q)>4:return y-q
      return eq(y)
     y=root(local,start,tol=1e-10).x
     if np.linalg.norm(y-q)<=2 and np.linalg.norm(eq(y))<1e-6 and all(np.linalg.norm(y-z)>.001 for z in cand):cand.append(y)
   Q=np.array(cand).reshape(-1,2)
   def arrives(Z):
    pot=np.array([integral(Z[0],q) for q in Z])
    val=.5*((Z-b)**2).sum(1)-f*pot
    alt=.5*((Z-b)**2).sum(1)-f*bilinear(psi,Z) if team!='cats' else val
    return (val-val.min())*A/f,(alt-alt.min())*A/f
   shift=np.ones(len(P))*np.nan
   dist=cdist(P,Q);i,j=linear_sum_assignment(np.where(dist<=2,dist,1e6))
   pairs={k:l for k,l in zip(i,j) if dist[k,l]<=2}
   solved=len(pairs)==len(P)
   if solved:
    Z=Q[[pairs[k] for k in range(len(P))]]
    dt,alt=arrives(Z)
   for k,y in enumerate(Q):
    world=W.all_pix2world([y/pixscale+center],0)[0]
    allr.append([team,fam,method,k,*world,np.linalg.det(jac(y)),np.linalg.norm(eq(y)),*b])
   for k,im in enumerate(g.image):
    l=pairs.get(k)
    if l is not None:shift[k]=dist[k,l]
    out.append([team,fam,method,im,l,shift[k],dt[k] if solved else None,alt[k] if solved and team!='cats' else None])
   summary.append([team,fam,method,len(P),len(Q),len(pairs),solved,max(dt) if solved else None,max(alt) if solved and team!='cats' else None,np.sqrt((shift**2).mean())])
def put(name,data,cols):
 df=pd.DataFrame(data,columns=cols.split());df.to_csv('lens/'+name+'.csv',index=False);return df
s=put('solutions',summary,'model family method n candidates matched complete span_days potential_days rms_image_arcsec')
r=put('stationary',out,'model family method image root_id offset_arcsec delay_days potential_days')
a=put('roots',allr,'model family method root_id RA Dec detA residual_arcsec betaWest betaNorth')
print(s[s.method=='all'].groupby('model').complete.sum())
print(s[s.family.isin([39,105,1])].round(4).to_string(index=False))
print(r[r.family==39].round(4).to_string(index=False))
