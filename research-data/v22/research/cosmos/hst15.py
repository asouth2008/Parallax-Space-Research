from img15 import *
def aper(a,pos,r):
 y,x=np.mgrid[-10:11,-10:11]
 pts=400-pos/.05;v=map_coordinates(a,[pts[:,None,None,1]+y,pts[:,None,None,0]+x],order=1,cval=np.nan)
 rad=np.hypot(x,y)*.05;mask=(rad>=.3)&(rad<.46)
 bg=np.nanmedian(v[:,mask],axis=1)
 w=np.mean([np.hypot(x+i,y+j)*.05<r for i in [-.4,-.2,0,.2,.4] for j in [-.4,-.2,0,.2,.4]],axis=0)
 return (v[:,w>0]@w[w>0]-w.sum()*bg)*.05**2
def reduce():
 regmap=register();ims=np.load(V/'planes.npz');aligned={};positions=[]
 for key,a in ims.items():
  v,m,e=regmap[key];y,x=np.mgrid[:801,:801]
  aligned[key]=map_coordinates(a,[y+v[1]/.05,x+v[0]/.05],order=1,cval=np.nan)
  positions.append([key,*v,m,e])
 h=[aligned[k] for k in ['hst04','hst38','hst39']];X=[peaks(a) for a in h]
 j,u,good=cross(X[0],X[1],.06);l,w,other=cross(X[0],X[2],.06)
 ok=good&other&(cKDTree(X[0]).query(X[0],k=2)[0][:,1]>.42)&(cKDTree(X[1]).query(X[1][j],k=2)[0][:,1]>.42)
 aim=np.array([.16,-.08]);d=np.linalg.norm(X[0]-aim,axis=1)
 print('target',X[0][d.argmin()],ok[d.argmin()])
 ok&=d>.9
 targets=np.vstack([aim,X[0][ok]])
 checks=[];allrows=[]
 for r in [.12,.16,.20]:
  f,g,h1=np.array([aper(a,targets,r) for a in h])
  good=(f>.3)&(g>.3)&(h1>.3)&(f<40)&(g<40)&(h1<40)
  good[0]=False
  for i,b in enumerate([g,h1]):
   v=b[good]/f[good]
   checks.append([r,i+1,f[0],b[0],b[0]/f[0],len(v),*np.percentile(v,[16,50,84]),b[0]/f[0]/np.median(v)])
  for i in np.where(good)[0]:allrows.append([r,*targets[i],f[i],g[i],h1[i]])
 df=pd.DataFrame(checks,columns='radius visit early late ratio n p16 median p84 normalized'.split())
 print(df.round(4).to_string(index=False));sc=pd.DataFrame(allrows,columns='radius e n first may21 may30'.split())
 a=sc[sc.radius==.16].copy();a['ratio']=.5*(a.may21+a.may30)/a['first'];print(a.sort_values('ratio').iloc[[0,1,2,-2,-1]].round(4).to_string(index=False))
 return dict(hst_test=df,hst_ref=sc,n300_offsets=pd.DataFrame(positions,columns='id east north matches median_sep'.split())),aligned
if __name__=='__main__':
 t,ims=reduce()
 for k,a in t.items():save(k,a)
