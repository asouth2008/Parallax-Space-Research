from skynodes import *
from scipy.ndimage import gaussian_filter
from scipy.optimize import least_squares
D=Path('vault22')
def ring():
 rates=[];output=[];images={};info=[];profiles=[]
 for b in ['150','200','356','444']:
  files=sorted(D.glob('jw0*clear-f'+b+'w*.npy'));arr=[np.load(k) for k in files];assert len(arr)==3
  lo,hi=np.nanpercentile(np.stack(arr)[:,72:150,68:154],[2,99.83])
  for j,(f,a) in enumerate(zip(files,arr)):
   m=json.load(open(f.with_suffix('.json')));info.append(m)
   p=(a-lo)/(hi-lo);q=np.uint8(255*np.arcsinh(p.clip(0,1)*12)/np.arcsinh(12));images[b+str(j)]=jpg(np.stack([q*.91,q*.97,q],axis=2).astype('u1'))
   for g in [.55,1.25]:
    z=gaussian_filter(a,g);theta=np.arange(144)*np.pi/72;ca,sa=np.cos(theta),np.sin(theta)
    x,y=np.meshgrid(np.arange(221.),np.arange(221.))
    def rad(u,x,y):
     X,Y=x-u[0],y-u[1];co,si=np.cos(u[4]),np.sin(u[4]);return np.hypot((X*co+Y*si)/u[2],(-X*si+Y*co)/u[3])
    def image(u,r):
     dx=ca*r;dy=sa*r*u[3]/u[2];co,si=np.cos(u[4]),np.sin(u[4])
     return u[0]+co*dx-si*dy,u[1]+si*dx+co*dy
    u=np.array([110,111,32.5,23.6,.14])
    for it in range(5):
     rs=np.linspace(24.,42.,181)[:,None];xx,yy=image(u,rs);F=map_coordinates(z,[yy,xx],order=1)
     v=(F-F.min(axis=0));weights=(v-v.max(axis=0)*.52).clip(0);rr=(weights*rs).sum(axis=0)/np.maximum(weights.sum(axis=0),1e-12);xx,yy=image(u,rr)
     u=least_squares(lambda x:(rad(x,xx,yy)-1)*32,u,loss='soft_l1',f_scale=.85,bounds=([98,98,28,20,-.35],[124,124,38,28,.5])).x
    d=rad(u,x,y)
    bg=np.median(a[(d>1.47)&(d<1.67)]);flux=[]
    for width in [.23,.32]:
     mask=(d>1-width)&(d<1+width);flux.append(np.sum(a[mask]-bg)*(.026/206264.806)**2*1e9)
    out=[b,j,m['date'],g,*u,u[2]*.026,u[3]*.026,*flux,bg]
    output.append(out)
    if g<1:
     xp,yp=image(u,np.linspace(20,44,121)[:,None]);v=map_coordinates(z,[yp,xp],order=1)
     for n in range(12):
      f1=v[:,n*12:(n+1)*12].mean(axis=1)-bg
      dv=np.linspace(20,44,121);W=(f1-.55*f1.max()).clip(0);profiles.append([b,j,n,(dv*W).sum()/W.sum()*.026,f1.max()])
 a=pd.DataFrame(output,columns='band visit date blur x y a b pa major minor inner wide background'.split())
 h=pd.DataFrame(profiles,columns='band visit sector radius peak'.split())
 print(a[a.blur<1].round(4).to_string(index=False))
 for (band,g),p in a.groupby(['band','blur']):
  p=p.reset_index(drop=True)
  for k in ['wide','inner','major','minor']:
   v=p[k];rates.append([band,g,k,v[0],v[1],v[2],(v[1:].mean()/v[0]-1)*100,100*(v[2]/v[1]-1)])
 r=pd.DataFrame(rates,columns='band blur quantity start first second change repeat'.split());print(r[r.blur<1].round(3).to_string(index=False))
 save('shock_ring',a);save('shock_test',r);save('shock_sectors',h);save('shock_images',pd.DataFrame(info));pack('ring22',dict(pix=images,fit=compact(a),test=compact(r),sectors=compact(h)))
if __name__=='__main__':ring()
