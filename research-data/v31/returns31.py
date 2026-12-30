"""Out-of-window phase transfer and independent transient positions."""
from core31 import *
from collect31 import fresh,sha
import pyarrow.parquet as pq
def phase():
 old=list(csv.DictReader(open(B/'v29/phase.csv')))
 alias=json.loads((B/'cosmos/assets/evidence29').read_text())['alias']
 k=alias['period']; t0=alias['minUT'][0]
 rows=[];C=[];A=[]
 for a in fresh():
  ident=a['fileSetName']+'_cat.parquet';p=R/ident
  cols=['ra','dec','psf_flux','psf_flux_err','aper02_flux','aper04_flux','image_flags','x_psf','y_psf','nn_distance']
  m={k:q.to_numpy() for k,q in zip(cols,pq.read_table(p,columns=cols).columns)}
  xy=np.c_[(m['ra']-136.35380362)*.341,m['dec']+70.06509319]*3600
  r=np.hypot(*xy.T);i=np.argmin(r);assert r[i]<.09
  val=m['psf_flux']
  if not C:
   ref=xy[(r>2)&(r<160)&(val>val[i]*.55)&(val<val[i]*1.85)&((m['image_flags']&3)==0)]
  d,j=cKDTree(xy).query(ref);C.append(np.where((d<.09)&((m['image_flags'][j]&3)==0),val[j],np.nan))
  rows.append(dict(id=ident,start=a['exposure_start_time'],end=a['exposure_end_time'],filedate=a['filedate'],context=a['crds_context'],sha256=sha(p),**{k:float(v[i]) for k,v in m.items()}))
 C=np.array(C,dtype=float);C=C[:,np.isfinite(C).all(0)];C=C/np.nanmedian(C,0);print('control',C.shape,flush=True)
 zero=np.nanmedian(C,1)
 minutes=lambda s:(Time(s)-Time('2026-12-18T00:00:00')).sec/60
 t=minutes([r['start'] for r in rows]);u=minutes([r['utc'] for r in old])
 signal=lambda tt:-np.cos(2*np.pi*(tt-t0)/k)
 y=np.array([float(r['flux']) for r in old]);x=signal(u)
 for day in [18,19]:
  ok=np.array([int(r['day'])==day for r in old]);y[ok]-=np.mean(y[ok]);x[ok]-=np.mean(x[ok])
 amp=y@x/(x@x)
 pred=signal(t)*amp
 def score(v):
  a=v/np.mean(v)-1;b=pred-pred.mean()
  return [np.corrcoef(a,b)[0,1],a@b/(b@b),np.std(a-b)/np.std(a)]
 v=np.array([[r[k] for r in rows] for k in ['psf_flux','aper02_flux','aper04_flux']]);cor=v/zero
 q=cor[0]/np.mean(cor[0])-1;ctrl=[score(c/zero)[0] for c in C.T]
 for r,tm,p,vv,zz in zip(rows,t,pred,q,zero):r.update(minute=tm,forecast=p,rel=vv,zero=zz)
 table('forecast.csv',rows)
 np.savez_compressed(O/'checks.npz',stars=C.astype('<f4'))
 ranges=lambda tag:[min(r[tag] for r in rows),max(r[tag] for r in rows)]
 dual=lambda tt:np.array([np.sin(np.pi*(tt-t0)/k),np.cos(np.pi*(tt-t0)/k)]).T
 beta=np.linalg.lstsq(dual(u),y-amp*x,rcond=None)[0];alt=pred+dual(t)@beta
 tests=[score(i)for i in cor];test=dict(n=len(t),trange=[t.min(),t.max()],minUT=t0,period=k,amp=amp,ctrl=[len(ctrl),min(ctrl),max(ctrl)],raw=score(v[0]),tests=tests,twice=np.std(q-alt)/np.std(q),x=ranges('x_psf'),y=ranges('y_psf'),flag=ranges('image_flags'),old=[min(float(r[a])for r in old) for a in ['x','y']])
 print(test,flush=True)
 test.update(points=np.round(np.c_[t,q,pred,alt],6).tolist())
 dump('phase.json',test)
def ap(z,radius=.22,x=0,y=0,sky=(.55,.88),step=.08,strict=None):
 sy,sx=np.array(z.shape)//2
 k=int(round(x))+sx;l=int(round(y))+sy
 u=z[l-14:l+15,k-14:k+15]
 if u.shape!=(29,29):return np.nan
 yy,xx=np.indices(u.shape)-14;xx=xx+k-x-sx;yy=yy+l-y-sy
 r=np.hypot(xx,yy)*step
 mask=(r>=sky[0])&(r<sky[1])&np.isfinite(u)
 if mask.sum()<26:return np.nan
 w=sum(((xx+i)**2+(yy+j)**2<(radius/step)**2)*.01 for i in np.arange(-.45,.5,.1)for j in np.arange(-.45,.5,.1))
 if np.sum(w*np.isfinite(u))<.92*w.sum():return np.nan
 return np.nansum((u-np.nanmedian(u[mask]))*w)*(step/206264.806)**2*1e15

def trans():
 bands={};rows=[]
 for p in sorted(R.glob('r01084*.npz')):
  d=json.loads(str(np.load(p)['meta']));tag=d['start'][5:10]+p.stem[-3:]
  a=cal(p.stem,240,False);b=cal(p.stem,240,True);bands.setdefault(tag,[]).append(a)
  rows.append(dict(tag=tag,id=d['id'],date=d['start'],x=d['xy'][0],y=d['xy'][1],ap20=ap(a,.2),ap30=ap(a,.3),ap44=ap(a,.44),strict=ap(b,.3)))
 table('epochs.csv',rows)
 S={k:np.nanmedian(v,0)for k,v in bands.items()}
 grid({k:z[185:296,185:296] for k,z in S.items()},'trans.jpg',236)
 t=[];controls=[]
 for a,b in [('11-07158','12-07158'),('11-07158','12-22158'),('12-07158','12-22158'),('12-06087','12-22087')]:
  v=S[b]-S[a];c=[]
  for i in range(-160,161,20):
   for j in range(-160,161,20):
    if np.hypot(i,j)<25:continue
    d=ap(v,.30,i,j)
    if np.isfinite(d):c.append(d);controls.append(dict(pair=b+a,x=i,y=j,diff=d))
  d=[ap(v,r)for r in [.2,.3,.44]]
  z=[r['ap30'] for r in rows if r['tag']==b]
  t.append(dict(start=a,end=b,first=ap(S[a],.3),last=ap(S[b],.3),delta=d,n=len(c),bg=np.median(c),mad=mad(c),lo=min(z),hi=max(z),above=int(sum(abs(np.array(c))>=abs(d[1])))))
  print(t[-1],flush=True)
 table('blank.csv',controls);dump('transient.json',t)
 np.savez_compressed(O/'stamps.npz',**{k:v[223:258,223:258].astype('<f4') for k,v in S.items()})
 for k,v in S.items():
  print(k,[round(r['ap30'],1)for r in rows if r['tag']==k])
  v=smooth(v[185:296,185:296],.75);q=np.clip(np.arcsinh(25*np.nan_to_num(v-np.nanmedian(v)))/3+.1,0,1)
  Image.fromarray(np.uint8(255*np.stack([q**1.35,q,q**.70],-1))).resize((270,270),Image.Resampling.BICUBIC).save(O/'figures'/('a'+k+'.webp'),quality=86)
if __name__=='__main__':trans();phase()
