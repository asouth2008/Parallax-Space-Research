"""Fixed-delay geometry against static dust texture, star and reverse controls."""
from fields31 import *
from astropy.coordinates import SkyCoord
from scipy.ndimage import shift
sn=SkyCoord(350.86570833,58.81372222,unit='deg')
loc=SkyCoord(350.25,58.2011111111,unit='deg')
theta=sn.separation(loc).rad; ang=loc.position_angle(sn).rad
axis=np.array([np.cos(ang),np.sin(ang)])
def surface(year,D=3400,t0=1680):
 c=(year-t0)*.30660139;d=((D+c)**2-D**2)/(2*(D+c-D*np.cos(theta)))
 return d,D-d*np.cos(theta),d*np.sin(theta)
def lag(year,end,D=3400,t0=1680):
 d,z,r=surface(year,D,t0);b=D-z
 c=(end-t0)*.30660139
 return 206264.806*(np.arccos(2*b*(c+D)/((c+D)**2+b*b-z*z))-theta)
def corr(a,b):
 m=np.isfinite(a+b)
 if m.sum()<700:return np.nan
 return np.corrcoef(a[m],b[m])[0,1]
def offset(b,h):
 u=np.isfinite(b)
 v=shift(np.where(u,b,0.),-axis*h/.08,order=1)
 return np.where(shift(u*1.,-axis*h/.08,order=1)>.99,v,np.nan)
def measure():
 keys=[24,47,48,49,50];A=[];B2=[];T=[];Q=[];records=[];meta=[];crops={}
 for key in keys:
  p,q=[next(R.glob('jw08527-o0%d*%s*.meta'%(key,b))) for b in ['444w','200w']]
  a=sw(p)[0];b=sw(q)[0];t=Time(json.loads(p.read_text())['start']);T.append(t);ref=stars(b,.08)
  A.append(a);B2.append(b);Q.append(ref)
  print(key,t.isot,surface(t.jyear),np.nanpercentile(a,[2,50,98]),np.nanpercentile(b,[2,50,98]),len(ref),flush=True)
  crops[str(key)]=a[225:476,225:476:1].astype('<f4')
 grid({str(k):v for k,v in zip(keys,A)},'echo.jpg',288)
 # Mask compact sources and wings using short-band peaks at every epoch.
 star=np.nanmax([smooth(b,.8)-smooth(b,4) for b in B2],0)
 m=(maximum_filter(star,9)>np.nanpercentile(star,98))
 med=np.nanmedian(A);h=np.nanpercentile(A,98)
 for k,a in zip(keys,A):
  u=np.clip(.47+np.arcsinh(2*np.nan_to_num(a-med)/(h-med))*.28,0,1)
  f=np.stack([u**.77,u**1.08,u**1.54],-1)
  Image.fromarray(np.uint8(255*f)).resize((404,404),Image.Resampling.LANCZOS).save(O/'figures'/('dust%d.webp'%k),quality=86)
 save([B2[-1]]*3,'short',360)
 def hp(a,sd):
  z=np.where(m,np.nan,a)
  q=smooth(z,1.3,.85)-smooth(z,sd,.4)
  return np.clip(q,-5*mad(q),5*mad(q))
 for i,(t,s) in enumerate(zip(T,T[1:])):
  regis=reg(Q[i],Q[i+1]);L=lag(t.jyear,s.jyear);F=lag(t.jyear,s.jyear,t0=1950)
  for sd in [13,6]:
   a,b=[hp(v,sd)for v in A[i:i+2]]
   a[:40]=a[-40:]=np.nan;a[:,:40]=a[:,-40:]=np.nan
   u,v,g=[offset(b,h)for h in [L,-L,F]]
   use=np.isfinite(u+v+g+b);a[~use]=np.nan
   rr=[]
   for y in range(40,660,155):
    for x in range(40,660,155):
     k=np.s_[y:y+155,x:x+155];r=[corr(a[k],q[k])for q in [b,u,v,g]]
     rr.append(r);records.append(dict(start=keys[i],end=keys[i+1],scale=sd,x=x,y=y,static=r[0],outward=r[1],reverse=r[2],late=r[3]))
   vals=np.array(rr)
   row=dict(start=keys[i],end=keys[i+1],utc=t.isot,utc2=s.isot,scale=sd,days=(s-t).jd,pred=L,late=F,forward=int((vals[:,1]>vals[:,0]).sum()),valid=int(np.isfinite(vals[:,1]).sum()),**regis)
   row.update({name:corr(a,q)for name,q in zip(['fixed','actual','back','delay'],[b,u,v,g])})
   if sd==13:
    dx=np.arange(-16,26)*.08
    curve=np.array([corr(a,offset(b,h))for h in dx])
    row['peak']=dx[curve.argmax()];row['max']=curve.max()
    row['curve']=np.round(curve,4).tolist()
   print(row|{'curve':None},flush=True);meta.append(row)
 table('echo.csv',records);dump('light.json',dict(theta=theta,ang=ang,epochs=[s.isot for s in T],z=surface(T[-1].jyear),scores=meta))
 np.savez_compressed(R/'acache.npz',A=A,S=B2,mask=m)
if __name__=='__main__':measure()
