"""M51. Fit in sky sectors, buffer each withheld sector by two beams."""
from align30 import *
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
from scipy.ndimage import maximum_filter,minimum_filter
import sys
def save(a,k):
 a.save(O/'figures'/(k+'.webp'),quality=86,method=6)
cases={'sky':(1.5,1.16,1),'wide':(2.3,1.16,1),'cube':(1.5,1.11,1),'psf':(1.5,1.16,1.25)}
for d in (7.59,8.4):
 for pc in (60,100):cases[f'{pc}_{d}']=(.206264806*pc/d,1.16,1)
def visuals(z,b):
 save(pic([z['r158'],np.sqrt(z['r062']*z['r158']),z['r062']],600),'lane')
 v=b['r158']/b['r062'];j,i=np.mgrid[-350:351,-350:351];r=np.hypot(j,i)
 m=np.array([np.nanmedian(v[(r>=k)&(r<k+10)]) for k in range(0,500,10)])
 c=np.clip(.45+2*np.log(v/np.interp(r,np.arange(5,505,10),m)),0,1)
 save(Image.fromarray(np.uint8(255*np.nan_to_num(np.stack([c,c**1.65,.13+(1-c)**1.8*.8],-1)))).resize((496,496)),'color')
 save(pic([b['w770']-.22*b['w300']]*3,496),'aromatic')
 save(pic([b['w2100'],b['w1130'],b['w770']-.22*b['w300']],496),'heat')
 a=np.zeros((*c.shape,4),np.uint8)
 for t,col in [(75,[60,240,245,216]),(150,[255,213,84,240])]:
  q=(b['co']>=t).astype(int)
  a[(maximum_filter(q,5)!=minimum_filter(q,5))&(minimum_filter(b['p'],5)>=.8)]=col
 a[b['p']<.8]=[8,14,32,172]
 Image.fromarray(a).resize((496,496)).save(O/'figures'/'gas.webp',lossless=True)
def sample():
 z=dict(np.load(R/'planes30.npz'));s={}
 for key,(w,maj,psf) in cases.items():
  b=match(z,w,maj,psf)
  if key=='sky':visuals(z,b)
  u=np.arange(-300,301);u=u[u%int(np.ceil(w/.08))==0]
  j,i=np.meshgrid(u,u);i=i.ravel();j=j.ravel()
  x=-i*.08;y=-j*.08;r=np.hypot(x,y);ix,iy=350+i,350+j
  m=(r>=4)&(r<=24)
  def at(a):return np.r_[a[iy[m],ix[m]],a[65,410]]
  v=b['r158']/b['r062']
  a=[np.r_[x[m],-4.80],np.r_[y[m],22.8]]+[at(b[k]) for k in ['p','co','zero','r062','r158','w770','w300','w1130','w2100']]
  for dx,dy in [(48,0),(-48,0),(0,48),(0,-48),(4,0),(-4,0),(0,4),(0,-4)]:
   a.append(at(np.roll(v,(-dy,dx),axis=(0,1))))
  s[key]=np.array(a,dtype='<f4')
 np.savez_compressed(O/'samples.npz',**s)
def run(a,k,name,minp=.80,coef=.22,rot=0,num=8,exclude=0,rmin=4,rmax=24,zero=False,ctrl=0):
 w=cases[k][0]
 x,y,p,g,z,o,h,f,t,u,v,*off=a.astype(float)
 r=np.hypot(x,y);dist=np.hypot(x+4.8,y-22.8)
 use=(p>=minp)&(r>=rmin)&(r<=rmax)&(dist>=exclude)&(np.min([o,h,f-coef*t,u,v],axis=0)>0)
 if ctrl:use&=(np.min(off[(ctrl-1)*4:ctrl*4],axis=0)>0)
 use[-1]=False
 # Last point is the pre-selected lane. Never train on it.
 test=((np.arctan2(y,x)/(2*np.pi)+rot)%1*num).astype(int)
 X=np.stack([np.ones(len(x)),np.log(r),np.log(r)**2,np.log(h/o),np.log(f-coef*t),np.log(u),np.log(v),*[np.log(a) for a in off]],axis=-1)
 Y=np.log(z if zero else g)
 models={'radius':[],'roman':[3],'webb':[4],'both':[4,3],'mid':[4,5,6],'all':[4,5,6,3]}
 if ctrl:
  for j in range(4):models[['E','W','N','S'][j]]=[4,7+4*(ctrl-1)+j]
 out={m:np.zeros(len(x)) for m in models};folds=[];px=np.stack([x,y],1)
 for j in range(num):
  te=(test==j)&use;te[-1]=(test[-1]==j)
  tr=use&(test!=j)&(cKDTree(px[te]).query(px)[0]>=2*w)
  row=dict(run=name,sector=j,n=int(te[:-1].sum()),train=int(tr.sum()))
  for m,l in models.items():
   A=X[:,[0,1,2]+l];coefit=np.linalg.lstsq(A[tr],Y[tr],rcond=None)[0]
   out[m][te]=A[te]@coefit
   row[m]=round(float(np.sqrt(np.mean((out[m][te&use]-Y[te&use])**2))),5)
   if m=='both':row['slope']=round(float(coefit[-1]),5)
  folds.append(row)
 def rm(a):return np.sqrt(np.mean(a[use]**2))
 def rd(a):return round(float(a),5)
 scores={m:rd(rm(v-Y)) for m,v in out.items()}
 A=X[use,:3];res=lambda a:a[use]-A@np.linalg.lstsq(A,a[use],rcond=None)[0]
 s=dict(run=name,fwhm=rd(w),n=int(sum(use)),**scores,better=sum(q['both']<q['webb'] for q in folds),sectors=num,rhoRCO=rd(spearmanr(res(X[:,3]),res(Y)).statistic),rhoRW=rd(spearmanr(res(X[:,3]),res(X[:,4])).statistic),rhoWCO=rd(spearmanr(res(X[:,4]),res(Y)).statistic),support=rd(p[-1]),lane=rd(np.exp(Y[-1])),**{'at_'+m:rd(np.exp(v[-1])) for m,v in out.items() if m in ['roman','both','webb','all']})
 print(name,s['n'],*[s[m] for m in models],s['better'],s['lane'],s['at_webb'],s['at_both'],s['support'],flush=True)
 if name=='sky':
  table('sectors.csv',folds)
  table('sightlines.csv',[dict(east=rd(x[i]),north=rd(y[i]),sector=test[i],support=rd(p[i]),co=rd(g[i]),romanRatio=rd(h[i]/o[i]),webb=rd(f[i]-coef*t[i]),f1130=rd(u[i]),f2100=rd(v[i]),**{'pred_'+m:rd(np.exp(q[i])) for m,q in out.items()},marker=int(i==len(x)-1)) for i in np.r_[np.where(use)[0],len(x)-1]])
 return s
def main():
 if '--extract' in sys.argv:sample()
 a=np.load(O/'samples.npz');rows=[run(a[k],k,k) for k in cases]
 for name,params in [('mask95',dict(minp=.95)),('blank0',dict(zero=True)),('nocorr',dict(coef=0)),('low',dict(coef=.14)),('high',dict(coef=.30)),('outer',dict(rmin=9)),('inside',dict(rmax=20)),('omit',dict(exclude=4.8)),('rotate',dict(rot=.0625)),('quadrant',dict(num=4)),('offset',dict(ctrl=1)),('jitter',dict(ctrl=2))]:
  rows.append(run(a['sky'],'sky',name,**params))
 table('robustness.csv',[dict(E='',W='',N='',S='',**{})|v for v in rows])
 dump('gas.json',rows)
if __name__=='__main__':main()
