"""Locked M51 extrapolation. Local line and thermal comparisons are descriptive only."""
from fields31 import *
def freeze():
 a=np.load(B/'v30/samples.npz')['sky'].astype(float)
 x,y,p,g,z,o,h,f,t,u,v,*_=a;r=np.hypot(x,y)
 ok=(p>=.8)&(r>=4)&(r<=24)&(np.min([o,h,f-.22*t,u,v],0)>0);ok[-1]=False
 X=design(r,h/o,f-.22*t)[ok]
 return dict(n=int(ok.sum()),coef=np.linalg.lstsq(X,np.log(g[ok]),rcond=None)[0].tolist(),low=X.min(0).tolist(),high=X.max(0).tolist())
def design(r,c,j):return np.c_[np.ones(r.size),np.log(r),np.log(r)**2,np.log(j),np.log(c)]
def maps31(t,xy):
 z=dict(np.load(R/(t+'31.npz')))
 for b,k in [('405','f405n-f444w'),('444','clear-f444w')]:z['w'+b]=sw('jw01783-o003*'+k,*xy)[0]
 return z
def measure(t,xy,z,width,model):
 b=match(z,width)
 for k,h in [('150',.08),('187',.09),('200',.09),('405',.14),('444',.15)]:
  b[k]=smooth(z['w'+k].astype(float),np.sqrt(width**2-h**2)/(.08*2.35482))
 cont=.25*b['150']+.75*b['200'];pa=(b['187']-cont)/(1-.75*.05)
 excess=b['405']-b['444'];heat=b['w2100'];g=b['co'];v=b['w770']-.22*b['w300']
 if width==1.5:
  save([pa]*3,t+'pa');save([pa,heat,np.where(b['p']>=.8,g,np.nan)],t+'tri')
  save([np.where(b['p']>=.8,g,np.nan)]*3,t+'gas');save([heat]*3,t+'hot')
  save([z['w187'],z['w200'],z['w150']],t+'st',396)
  grid(dict(Pa=pa,CO=np.where(b['p']>=.8,g,np.nan),MIRI=heat,Br=excess,stars=cont,Roman=b['r158']/b['r062']),t+'lane.jpg')
 step=int(np.ceil(width/.08));a=np.arange(-int(330/step),int(330/step)+1)*step;j,i=np.meshgrid(a,a)
 pix=lambda a:a[(350-j).flatten(),(350-i).flatten()]
 e,n=i.ravel()*.08,j.ravel()*.08
 x=e+3600*np.cos(np.deg2rad(47.195))*(xy[0]-202.469);y=n+3600*(xy[1]-47.195)
 r=np.hypot(x,y);X=design(r,pix(b['r158']/b['r062']),pix(v));pred=np.exp(X@model['coef']);gas=pix(g)
 ok=(pix(b['p'])>=.8)&np.isfinite(X).all(1)&(pix(heat)>0)&np.isfinite(pix(pa+excess))&(gas>0)
 if t=='m':ok&=(r>=4)&(r<=24)
 inside=(X[:,3:]>=model['low'][3:])&(X[:,3:]<=model['high'][3:])
 supported=inside.all(1)&(r>=4)&(r<=24)
 u=x-1.409;l=y-.929;rad=np.hypot(u,l);jet=(np.abs(u*.94+l*.342)<rad*.342)&(rad<30)
 sector=(np.floor((e+28)/14)+4*np.floor((n+28)/14)).astype(int)
 near=pix(cont);line=pix(pa);hot=pix(heat)
 def corr(a,b,m=ok):
  m=m&np.isfinite(a+b)
  return spearmanr(a[m],b[m]).statistic if m.sum()>5 else np.nan
 # Constant continuum offsets cancel in a rank comparison. Also remove local continua.
 p1=pix(pa-smooth(pa,50,.5));g1=pix(g-smooth(np.where(b['p']>=.8,g,np.nan),50,.35))
 off=[]
 for dy,dx in [(0,60),(0,-60),(60,0),(-60,0)]:
  q=np.roll(pa,(dy,dx),(0,1));q[:max(0,dy)]=np.nan;q[:, :max(0,dx)]=np.nan
  if dy<0:q[dy:]=np.nan
  if dx<0:q[:,dx:]=np.nan
  off.append(corr(pix(q),gas))
 block=[(int(k),corr(line,gas,ok&(sector==k)),corr(line,hot,ok&(sector==k)))for k in np.unique(sector[ok]) if np.sum(ok&(sector==k))>=8]
 res=dict(field=t,width=width,n=int(ok.sum()),supported=int(sum(ok&supported)),predictors=int(sum(ok&inside.all(1))),lo=min(r[ok]),hi=max(r[ok]),medPred=np.median(pred[ok]),medCO=np.median(gas[ok]),ratio=np.median(pred[ok]/gas[ok]),rmse=np.mean(np.log(pred[ok]/gas[ok])**2)**.5,co=corr(line,gas),mid=corr(line,hot),br=corr(line,pix(excess)),sub=corr(p1,g1),off=off,control=corr(near,gas),jet=corr(line,gas,ok&(rad>8)&~jet),faint=corr(line,gas,ok&(near<np.percentile(near[ok],85))),changes=[corr(pix(b['187']-a*b['200']-(c-a)*b['150']),gas) for a,c in [(.6,1),(.9,1),(.75,.97),(.75,1.03)]],block=block)
 print(res|{'block':len(block)},flush=True)
 if width==1.5:
  keys='east north radius block p co f150 f187 f200 pa heat f405 f444 ratio f770c pred jet'.split()
  rows=[dict(zip(keys,q))for q in np.c_[x,y,r,sector,pix(b['p']),gas,pix(b['150']),pix(b['187']),pix(b['200']),line,hot,pix(b['405']),pix(b['444']),np.exp(X[:,4]),pix(v),pred,jet][ok].round(6)]
  table(t+'line.csv',rows)
 return res
if __name__=='__main__':
 model=freeze();dump('frozen.json',model);print(model,flush=True);res=[]
 for t,xy in zip('mn',centres):
  z=maps31(t,xy)
  for w in [1.5,2.3]:res.append(measure(t,xy,z,w,model))
 dump('material.json',res)
