"""GO 1098 WFI09. Split at a long gap. Select one signal on the earlier side. Freeze shape before test."""
from fields31 import *
from extra33 import read,series,get,sha,ThreadPoolExecutor,run
import pyarrow.parquet as pq
from scipy.ndimage import shift
def main():
 tags=list(series())
 paths=[R/q[1] for q in tags if(R/q[1]).is_file()]
 lookup={t['fileSetName']:t for t in read('roman')}
 t0=Time(lookup[paths[0].name[:-12]]['exposure_start_time']).mjd
 cats=[];rows=[];old=[]
 c=np.cos(np.deg2rad(33.59958))
 v32=next(csv.DictReader(open(B/'v32/checksouth.csv')))
 coord=np.array([float(v32['ra'])*c,float(v32['dec'])])*3600
 for i,p in enumerate(paths):
  r=lookup[p.name[:-12]];start=r['exposure_start_time'];t=(Time(start).mjd-t0)*24
  cols='ra dec psf_flux psf_flux_err aper02_flux aper04_flux psf_flags warning_flags image_flags image_flags2 x_psf y_psf nn_distance'.split()
  tab=np.array([q.to_numpy() for q in pq.read_table(p,columns=cols).columns],dtype=float).T
  x=tab[:,:2]*[c*3600,3600]
  good=np.isfinite(x).all(1);x=x[good];tab=tab[good];tree=cKDTree(x)
  if i==0:
   ref=(tab[:,2]>700)&(tab[:,2]<5e5)&(tab[:,12]>1.25)&(tab[:,6:10]==0).all(1)
   u=x[ref];positions=tab[ref,:2];print(len(u),'references')
  d,j=tree.query(u);z=tab[j].copy()
  z[(d>.12)|(z[:,6:10]!=0).any(1)|(z[:,2:6]<=0).any(1)]=np.nan
  cats.append(z)
  old_d,k=tree.query(coord);old.append([old_d,tab[k,2],tab[k,8],tab[k,6]])
  rows.append(dict(seq=i,id=p.name,sha256=sha(p),start=start,end=r['exposure_end_time'],filedate=r['filedate'],h=t,suspectSep=old_d,suspectPSF=tab[k,2],iq=tab[k,8],psfflag=tab[k,6]))
 a=np.stack(cats,axis=1);t=np.array([r['h']for r in rows]);meas=np.isfinite(a[:,:,2]);train=t<24;test=t>=24
 good=(meas[:,train].mean(1)>.8)&(meas[:,test].mean(1)>.8)
 a=a[good];positions=positions[good]
 print(len(a),'complete',train.sum(),test.sum(),'range',t[train].max(),t[test].min())
 med=np.nanmedian(a[:,train],1);q=a/med[:,None,:]
 norm=np.nanmedian(q,axis=0);rel=q/norm
 # Choose strongest sinusoidal least squares signal, robust winsorization, 1–9 h
 freq=np.linspace(1/9,1,380)
 fit=[]
 for i in range(len(a)):
  r=rel[i,:,2];m=train&np.isfinite(r)
  e=mad(r[m]);y=np.clip(r[m],np.median(r[m])-5*e,np.median(r[m])+5*e)
  theta=2*np.pi*freq[:,None]*t[m]
  f=np.stack([np.ones_like(theta),np.cos(theta),np.sin(theta)],axis=2)
  coef=(np.linalg.pinv(f)@y)
  chi=np.mean((f@coef[:,:,None]-y[None,:,None])**2,axis=1).ravel()
  j=np.argmin(chi);s=coef[j]
  fit.append((1-chi[j]/np.var(y),i,1/freq[j],s,np.hypot(s[1],s[2])))
 rank=sorted(fit,reverse=True)
 def assess(data,model):
  m=test&np.isfinite(data)
  return float(1-np.mean((data[m]-model[m])**2)/np.mean((data[m]-1)**2))
 def score(rec):
  gain,i,period,coef,amp=rec
  y=rel[i,:,2];phase=2*np.pi*t/period;model=coef[0]+coef[1]*np.cos(phase)+coef[2]*np.sin(phase)
  return dict(ra=positions[i,0],dec=positions[i,1],train=gain,period=period,coef=coef.tolist(),amp=amp,flux=med[i,2],test=assess(y,model),aper2=assess(rel[i,:,4],model),aper4=assess(rel[i,:,5],model))
 selected=score(rank[0]);i=rank[0][1];s=rank[0][3];w=2*np.pi*t/selected['period'];model=s[0]+s[1]*np.cos(w)+s[2]*np.sin(w)
 ctr=np.argsort(abs(np.log(med[:,2]/med[i,2])))[1:51];ctrl=[assess(rel[j,:,2],model) for j in ctr]
 print(selected,'detector',np.nanpercentile(a[i,:,10:12],[5,95],axis=0),flush=True)
 print('second',score(rank[1]),'ctr',np.percentile(ctrl,[5,50,95]))
 for j,row in enumerate(rows):
  row.update(f=a[i,j,2],err=a[i,j,3],a02=a[i,j,4],a04=a[i,j,5],x=a[i,j,10],y=a[i,j,11],nn=a[i,j,12],zpPSF=norm[j,2],zpA02=norm[j,4],zpA04=norm[j,5],v=rel[i,j,2],small=rel[i,j,4],large=rel[i,j,5],prediction=model[j],ctrl=mad(rel[ctr,j,2]))
 table('series.csv',rows);table('training.csv',[score(r)for r in rank[:15]])
 old=np.array(old);ok=(old[:,0]<.12)&(old[:,2]==0)&(old[:,3]==0)
 print('v32',sum(ok),len(paths),len(tags))
 pairs=lambda y: [[round(h,4),round(v,5)]for h,v in zip(t,y)if np.isfinite(v)]
 dump('session.json',dict(top=selected,n=len(a),counts=[train.sum(),test.sum()],controls=np.percentile(ctrl,[5,50,95]).tolist(),old=ok.sum(),psf=pairs(rel[i,:,2]),ap=pairs(rel[i,:,5]),det=np.nanpercentile(a[i,:,10:12],[5,95],axis=0).tolist(),nn=med[i,12]))
if __name__=='__main__':
 with ThreadPoolExecutor(3)as pool:list(pool.map(run,[t for t in series()if not (R/t[1]).exists()]))
 main()
