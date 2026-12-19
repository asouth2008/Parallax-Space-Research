"""Registered photometry and coverage controls for two reported transients and a field star."""
import numpy as np, json
from scipy.ndimage import gaussian_filter as gf, maximum_filter
from scipy.spatial import cKDTree
from pathlib import Path
from PIL import Image
root=Path('out');fig=root/'figures';fig.mkdir(exist_ok=True,parents=True)
def mad(a):return 1.4826*np.nanmedian(abs(a-np.nanmedian(a)))
def smooth(z,sd):
 w=gf(np.isfinite(z).astype(float),sd)
 return np.where(w>.65,gf(np.nan_to_num(z),sd)/w,np.nan)
def ap(z,radius=.22,x=0,y=0,sky=(.55,.88),step=.11,strict=None):
 sy,sx=np.array(z.shape)//2
 k=int(round(x))+sx;l=int(round(y))+sy
 u=z[l-10:l+11,k-10:k+11]
 if u.shape!=(21,21):return np.nan
 yy,xx=np.indices(u.shape)-10;xx=xx+k-x-sx;yy=yy+l-y-sy
 r=np.hypot(xx,yy)*step
 mask=(r>=sky[0])&(r<sky[1])&np.isfinite(u)
 if mask.sum()<26:return np.nan
 w=sum(((xx+i)**2+(yy+j)**2<(radius/step)**2)*.01 for i in np.arange(-.45,.5,.1)for j in np.arange(-.45,.5,.1))
 if np.sum(w*np.isfinite(u))<.92*w.sum():return np.nan
 return np.nansum((u-np.nanmedian(u[mask]))*w)*(step/206264.806)**2*1e15
def peaks(z):
 h=smooth(z,.9)-smooth(z,3)
 v=np.nan_to_num(h,nan=-100);r=np.hypot(*(np.indices(v.shape)-320))
 p=np.where((v==maximum_filter(v,9))&(r>20)&(r<290)&(v>np.nanpercentile(h,99.65)))
 return np.array(p).T*.11
def check(ref,z):
 a=peaks(ref);b=peaks(z)
 d,j=cKDTree(b).query(a);good=(d<.35)&(cKDTree(a).query(b)[1][j]==np.arange(len(a)))
 return dict(n=int(good.sum()),median=np.median(d[good]),p90=np.percentile(d[good],90),offset=np.median(b[j[good]]-a[good],axis=0).tolist(),shiftN=int((cKDTree(b).query(a+np.array([2,0]))[0]<.35).sum()))
records=[];fields={};native={};maps={};allz={}
for p in sorted(Path('work').glob('r*_wfi*.npz')):
 with np.load(p) as f:
  r=json.loads(str(f['record']));k=p.stem;field=r['field'];band=k[-4:].upper();det=k.split('_')[2].upper();day=r['start'][5:10]
  if not r['valid']:continue
  epoch={'A':{'11-05':'early','11-16':'middle','11-17':'middle','12-15':'late'},'B':{'11-07':'early','12-01':'middle','12-07':'late'}}.get(field,{}).get(day,det)
  v=f['raw'].astype(float);dq=f['dq'];z=f['z'].astype(float)
  x,y=r['xy'];dx=x-round(x);dy=y-round(y)
  scale=206264.806*np.sqrt(r['sr'])
  yy,xx=np.indices(v.shape)-15;dist=np.hypot(xx-dx,yy-dy)
  strict=v.copy();strict[dq!=0]=np.nan
  v[(dq&3)!=0]=np.nan
  r.update(day=day,band=band,detector=det,epoch=epoch,flag=int(np.bitwise_or.reduce(dq[dist<2])),warm=float(dist[(dq&4096)!=0].min()) if (dq&4096).any() else None)
  for lab,t in [('native',v),('clean',strict)]:
   for rad in [.20,.30,.44]:
    val=ap(t*r['conv'],rad,dx,dy,step=scale)
    r[lab+str(round(rad*100))]=val if np.isfinite(val) else None
  records.append(r)
  native[k]=np.stack([f['raw'],f['err']])
  native[k+'_dq']=dq
  allz[k]=z
  fields.setdefault((field,band),{}).setdefault(epoch,[]).append(k)
def image(z,key,low,high,signed=False):
 v=np.nan_to_num(z,nan=float(low))
 if signed:
  t=np.clip(np.arcsinh(v/high*2)/np.arcsinh(2),-1,1)[:,:,None]
  rgb=np.maximum(t,0)*[1,.71,.35]+np.maximum(-t,0)*[.24,.75,1]+.035
 else:
  t=np.clip(np.arcsinh(np.maximum((v-low)/(high-low),0)*8)/np.arcsinh(8),0,1)[:,:,None]
  rgb=np.clip(t**[1.22,1,.78]+[.01,.023,.06],0,1)
 Image.fromarray((np.clip(rgb,0,1)*255).astype('u1')).resize((404,404),Image.Resampling.BICUBIC).save(fig/(key+'.jpg'),quality=89,optimize=True)
tests={};controls=[]
for (field,band),epochs in fields.items():
 if field=='P' or len(epochs)<3:continue
 key=field+band;test=dict(epochs=[],contrasts=[])
 def stack(keys):
  return np.nanmedian([allz[k] for k in keys],axis=0)
 S={epoch:stack(keys) for epoch,keys in epochs.items()}
 for tag in ['early','middle','late']:
  z=S[tag];names=epochs[tag]
  row=dict(epoch=tag,n=len(names),id=names,registration=check(S['early'],z),ap20=ap(z,.20),ap30=ap(z,.30),ap44=ap(z,.44),dets=[])
  for det in sorted(set(k.split('_')[2] for k in names)):
   zz=stack([k for k in names if det in k])
   row['dets'].append([det,ap(zz,.2),ap(zz,.30)])
  test['epochs'].append(row)
  maps[key+tag]=z[280:361,280:361].astype('f4')
 bg=np.nanmedian(S['early'][276:365,276:365])
 # Identical stretch within a time triplet after removal of a constant field median.
 for tag,z in S.items():
  v=smooth(z,.7)[280:361,280:361]
  image(v-np.nanmedian(v),key+tag,-.07 if field=='A' else -.018,.45 if field=='A' else .17)
 for a,b in [('middle','early'),('late','early'),('late','middle')]:
  u,v=S[a],S[b];diff=u-v
  if b=='early':
   h=smooth(diff,.8)[280:361,280:361]
   image(h-np.nanmedian(h),key+a+'diff',0,.20 if field=='A' else .085,True)
  points=[(x,y) for x in range(-84,85,14) for y in range(-84,85,14) if 15<np.hypot(x,y)<85]
  # B has a bright diffraction pattern about 50 grid pixels off axis.
  ring=[(-37+50.25*np.cos(t),-34+50.25*np.sin(t)) for t in np.arange(36)*np.pi/18 if np.hypot(-37+50.25*np.cos(t),-34+50.25*np.sin(t))>12] if field=='B' else []
  row=dict(pair=a+'-'+b,tests=[])
  for rad in [.20,.30]:
   def testset(offsets):
    c=np.array([ap(u,rad,x,y)-ap(v,rad,x,y)for x,y in offsets]);c=c[np.isfinite(c)]
    return c
   c=testset(points);ringv=testset(ring);m=ap(u,rad)-ap(v,rad)
   row['tests'].append(dict(radius=rad,n=len(c),delta=m,altSky=ap(u,rad,sky=(.67,1.01))-ap(v,rad,sky=(.67,1.01)),smooth=ap(smooth(u,1.05),rad)-ap(smooth(v,1.05),rad),med=np.median(c),noise=mad(c),rank=int((abs(c-np.median(c))>=abs(m-np.median(c))).sum()),ringN=len(ringv),ringMAD=mad(ringv) if len(ringv) else None,ringMed=np.median(ringv) if len(ringv) else None))
   controls.append(dict(key=key,pair=row['pair'],rad=rad,offsets=c.tolist(),ring=ringv.tolist()))
  test['contrasts'].append(row)
 tests[key]=test
 print(key,[(r['epoch'],r['n'],round(r['ap20'],2),r['registration']['n'])for r in test['epochs']],[(round(r['tests'][0]['delta'],1),round(r['tests'][0]['noise'],1))for r in test['contrasts']])
np.savez_compressed(root/'stamps.npz',**native,**maps)
(root/'controls.json').write_text(json.dumps(controls,default=float,allow_nan=False,separators=(',',':')))
(root/'roman.json').write_text(json.dumps(dict(records=records,tests=tests),default=float,allow_nan=False,separators=(',',':')))
