"""Velocity of the line peak. Disk and phase controls, no direct halo decomposition."""
from velocity32 import *
def main():
 result=[];fits32=[];gridrows=[];spec=[];outs={}
 for field in 'mn':
  d=np.load(R/('velocity'+field+'.npz'));T=d['T'];X,Y=d['x'],d['y']
  a=np.genfromtxt(B/('v31/'+field+'line.csv'),delimiter=',',names=True)
  assert np.isfinite(T).all()
  if field=='m':spec.append(T)
  else:spec.append(T[:-1])
  for cut,span,inc,pa,ce,cn,rmin in ([(6,30,22,173,1.409,.929,8),(8,30,22,173,1.409,.929,8),(6,20,22,173,1.409,.929,8),(6,45,22,173,1.409,.929,8),(6,30,17,170,1.409,.929,8),(6,30,27,176,1.409,.929,8),(6,30,22,173,0,0,8),(6,30,22,173,1.409,.929,16)] if field=='m' else [(6,30,22,173,1.409,.929,8)]):
   v,p,s,w,n,I=profile(T,span)
   e=X-ce;l=Y-cn;t=np.deg2rad(pa)
   u=e*np.sin(t)+l*np.cos(t);h=(e*np.cos(t)-l*np.sin(t))/np.cos(np.deg2rad(inc));r=np.hypot(u,h)
   j=u/r;k=h/r;g=(r>=rmin)&(r<=24)&(s>=cut)&np.isfinite(v)&(abs(v)<165)
   g[-1]=False
   sector=np.floor(np.mod(np.arctan2(e,l)*4/np.pi,8)).astype(int)
   def fit(tr):
    return least_squares(lambda b:b[0]+b[1]*j[tr]-v[tr],[0,60],loss='soft_l1',f_scale=10).x
   def errs(test,c,A,zero):
    return np.array([v[test]-q for q in (c+A*j[test],zero,c-A*j[test],c+A*k[test])])
   def metrics(E):
    return dict(zip(['disk','constant','reversed','quarter'],np.median(abs(E),1)))
   if field=='m':
    c,A=fit(g);scores=[];amp=[]
    for i in range(8):
     test=g&(sector==i);train=g&(cKDTree(np.c_[X[test],Y[test]]).query(np.c_[X,Y])[0]>3)
     b=fit(train);amp.append(b[1]);errors=errs(test,*b,np.median(v[train]))
     scores.append(errors)
     if not result:fits32.append(dict(sector=i,n=int(test.sum()),train=int(train.sum()),c=b[0],amp=b[1],**metrics(errors)))
    row=dict(cut=cut,span=span,inc=inc,pa=pa,east=ce,north=cn,rmin=rmin,n=int(g.sum()),c=c,A=A,lo=min(amp),hi=max(amp),**metrics(np.hstack(scores)))
    result.append(row)
    print('fit',np.round(list(row.values()),2))
    if len(result)>1:continue
    ref=(c,A,np.median(v[g]));print('sector',np.round([[f['disk'],f['constant']]for f in fits32],1))
   else:
    g=(s>=cut)&np.isfinite(v)&(abs(v)<165);g[-1]=False
    outs['north']=dict(n=int(g.sum()),radius=[min(r[g]),max(r[g])],**metrics(errs(g,*ref)));print('north',outs['north'])
   c,A=ref[:2];pred=c+A*j
   for m in range(len(a)+(field=='m')):
    gridrows.append(dict(field=field,idx=m,east=X[m],north=Y[m],r=round(r[m],4),v=round(v[m],4),pred=round(pred[m],4),sn=round(s[m],3),K=round(n[m],4),intensity=round(I[m],3),peak=p[m],use=int(g[m]),sector=sector[m]))
   outs[field]=np.round(np.c_[X[g],Y[g],v[g],pred[g],s[g]],2).tolist()
   if field=='m':
    # Independent noise perturbations estimate conditional sensitivity. Hanning and beam covariance omitted.
    sim=T[-1]+np.random.default_rng(32).normal(0,n[-1],(2000,120))
    outs['marker']=dict(v=v[-1],pred=pred[-1],noise=n[-1],sn=s[-1],integral=I[-1],spread=np.percentile(profile(sim)[0],[16,84]).tolist(),line=T[-1].round(4).tolist())
    print('marker',v[-1],pred[-1],outs['marker']['spread'])
    outs['ratio']=np.median(I[:-1][g[:-1]]/a['co'][g[:-1]])
 outs.update(fits=result,folds=fits32)
 table('gas32.csv',gridrows);dump('flow.json',outs)
 np.savez_compressed(O/'co32.npz',kelvin100=np.int16(np.round(100*np.vstack(spec))))
if __name__=='__main__':main()
