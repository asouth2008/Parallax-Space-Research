"""Cas A. Blind 2D search, using the v31 empirical radial drift as a fixed competitor."""
from fields31 import *
from astropy.coordinates import SkyCoord
from scipy.ndimage import shift
from scipy.signal import correlate
sn=SkyCoord(350.86570833,58.81372222,unit='deg')
def surface(theta,year,D=3400,t0=1680):
 q=(year-t0)*.30660139; d=q*(2*D+q)/(2*(q+D*(1-np.cos(theta))))
 return d,D-d*np.cos(theta),d*np.sin(theta)
def geometry(theta,t,h,rad,D=3400,t0=1680):
 d,z,r=surface(theta,t,D,t0);b=D-z
 c=(h-t0)*.30660139
 flat=206264.806*(np.arccos(2*b*(c+D)/((c+D)**2+b*b-z*z))-theta)
 d1,z1,r1=surface(theta+rad/206264.806,h,D,t0)
 return flat,float(np.rad2deg(np.arctan((z1-z)/(r1-r)))),d,z,r
def peak(a,b,lim=16):
 m=np.isfinite(a);n=np.isfinite(b)
 a=np.nan_to_num(a);b=np.nan_to_num(b);m=m.astype(float);n=n.astype(float)
 k=len(a)//2;w=np.s_[k-lim:k+lim+1,k-lim:k+lim+1]
 c=lambda a,b:correlate(b,a,mode='same',method='fft')[w]
 count=c(m,n);s=c(a,n);t=c(m,b)
 z=(c(a,b)-s*t/count)/np.sqrt((c(a*a,n)-s*s/count)*(c(m,b*b)-t*t/count))
 z[count<max(800,.66*count[lim,lim])]=np.nan
 if not np.isfinite(z).any():return None
 i,j=np.unravel_index(np.nanargmax(z),z.shape)
 frac=lambda a,b,c:.5*(a-c)/(a+c-2*b)
 edge=min(i,j,2*lim-i,2*lim-j)==0
 sub=np.zeros(2)if edge else np.array([frac(*z[i-1:i+2,j]),frac(*z[i,j-1:j+2])])
 return (np.array([i,j])-lim+np.nan_to_num(sub))*.08,z[i,j],edge,z
def move(b,h):
 v=np.isfinite(b)
 return np.where(shift(v*1.,-h/.08,order=1)>.995,shift(np.nan_to_num(b),-h/.08,order=1),np.nan)
def corr(a,b):
 m=np.isfinite(a+b)
 if m.sum()<800:return np.nan
 return np.corrcoef(a[m],b[m])[0,1]
def run():
 meta=[];tiles=[];images={};mapset={}
 for name,keys,pairs in [('Greebo',[22,52,23,49,50],[(0,2),(0,1),(1,2),(3,4)]),('Maki',[37,38],[(0,1)]),('Luna',[43,44],[(0,1)])]:
  A=[];Q=[];S=[];T=[]
  for k in keys:
   p=next(R.glob('jw08527-o0%d*f444w.meta'%k));q=next(R.glob('jw08527-o0%d*f[02]*.meta'%k))
   d=json.loads(p.read_text());T.append(Time(d['start']));a=sw(p)[0];s=sw(q)[0]
   A.append(a);S.append(s);Q.append(stars(s,.08))
   images[str(k)]=a
  loc=SkyCoord(d['ra'],d['dec'],unit='deg');theta=sn.separation(loc).rad;ang=loc.position_angle(sn).rad
  axis=np.array([np.cos(ang),np.sin(ang)]);cross=axis[::-1]*[1,-1]
  low,high=np.nanpercentile(A,[7,98.8])
  for k,a in zip(keys,A):
   if k in [52,49,50]:continue
   u=np.clip(np.arcsinh(5*np.nan_to_num(a-low)/(high-low))/np.arcsinh(6),0,1)
   Image.fromarray(np.uint8(255*np.stack([u**.75,u**1.13,u**1.61],-1))).resize((360,360),Image.Resampling.LANCZOS).save(O/'figures'/('wave%d.webp'%k),quality=79,method=6)
  for i,j in pairs:
   regis=reg(Q[i],Q[j]);off=np.array([regis['dy'],regis['dx']]);t,h=T[i].jyear,T[j].jyear;days=(T[j]-T[i]).jd
   L=geometry(theta,t,h,0)[0];emp=.0179*days
   for sd,percent,r in [(13,98,9),(7,96,13)]:
    star=np.nanmax([smooth(b,.8)-smooth(b,4) for b in [S[i],S[j]]],0)
    mask=maximum_filter(star,r)>np.nanpercentile(star,percent)
    def hp(a):
     z=np.where(mask,np.nan,a);q=smooth(z,1.3,.85)-smooth(z,sd,.4)
     return np.clip(q,-5*mad(q),5*mad(q))
    a,b=hp(A[i]),hp(A[j]);cut=np.s_[40:661,40:661]
    delta,pk,edge,heat=peak(a[cut],b[cut]);v=delta-off;rad=v@axis
    models=dict(static=0*axis,emp=emp*axis,back=-emp*axis,flat=L*axis,across=emp*cross,free=v)
    preds={k:move(b,q+off)for k,q in models.items()}
    ref=np.where(np.isfinite(sum(preds.values())),a,np.nan)
    scores=lambda l:{k:corr(ref[l],q[l])for k,q in preds.items()}
    sc=scores(cut);blocks=[];z=[]
    for y in range(40,660,155):
     for x in range(40,660,155):
      sl=np.s_[y:y+155,x:x+155];res=peak(a[sl],b[sl])
      if res is None:continue
      u,best,e,_=res;u-=off;ok=not e and best>.2
      f=scores(sl);blocks.append(list(f.values()))
      tiles.append(dict(start=keys[i],end=keys[j],sd=sd,x=x,y=y,dy=u[0],dx=u[1],rad=u@axis,perp=u@cross,pk=best,use=int(ok),**f))
      if ok:z.append([u@axis,u@cross])
    m=np.array(blocks);args=geometry(theta,t,h,rad)
    row=dict(name=name,start=keys[i],end=keys[j],ra=d['ra'],dec=d['dec'],theta=theta,ang=ang,utc=T[i].isot,utc2=T[j].isot,t=t,days=days,sd=sd,shift=v.tolist(),rad=rad,perp=v@cross,rate=rad*1000/days,edge=bool(edge),peak=pk,flat=L,expected=emp,geom=list(args),sc=sc,reg=regis,blocks=len(z),support=int(np.isfinite(m[:,1]).sum()),wins=(m[:,1:,None]>m[:,None,:1]).sum(0).ravel().tolist(),iq=np.percentile(z,[25,50,75],0).tolist()if z else [])
    print(name,keys[i],keys[j],sd,'stars',regis['n'],np.round(off,3),'pred,fit,flat,tilt',np.round([emp,rad,v@cross,L,args[1]],3),'corr',np.round(list(sc.values()),3),'n',len(z),'wins',row['wins'],'med',np.round(row['iq'],2).ravel(),flush=True)
    if sd==13:mapset[str(keys[i])+'_'+str(keys[j])]=np.int16(np.round(10000*heat))
    meta.append(row)
 table('tiles32.csv',tiles);dump('rays.json',meta);np.savez_compressed(O/'correlations.npz',**mapset)
if __name__=='__main__':run()
