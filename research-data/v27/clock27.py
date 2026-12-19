"""Held-out WASP-4 transit timing. TIME in barycentric days TDB."""
import numpy as np,json,csv
from astropy.io import fits
from tess27 import ids
from pathlib import Path
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(27004)
ref=next(r for r in csv.DictReader(open('raw/exo.csv')) if 'STEFANSSON_2025' in r['pl_refname'])
t0=float(ref['pl_tranmid'])-2457000;period=float(ref['pl_orbper'])
def med(y):return float(np.median(y))
def fit(x,y,width,ing):
 # Weighted shape is a symmetric trapezoid with an extra shallow curvature term.
 def fun(dt,report=False):
  t=np.abs(x-dt)
  z=np.clip((width/2-t)/ing,0,1)*(1-.12*(t/(width/2))**2)
  a,b,d=np.linalg.lstsq(np.column_stack([np.ones(len(x)),x/10000,-z]),y,rcond=None)[0]
  res=y-a-b*x/10000+d*z
  if report:return d/a,1.4826*med(abs(res))/a,(y-a-b*x/10000)/a
  return res@res
 o=minimize_scalar(fun,method='bounded',bounds=(-500,500))
 return o.x,*fun(o.x,True)
def trials(name):
 f=fits.open('raw/'+name+'_lc.fits');h=f[0].header;d=f[1].data;sc=h['SECTOR']
 assert h['TICID']==402026209 and f[1].header['TIMESYS']=='TDB' and f[1].header['BJDREFI']==2457000
 use=(d['QUALITY']==0)&np.isfinite(d['TIME']+d['PDCSAP_FLUX']+d['SAP_FLUX'])
 t=d['TIME'][use];p=d['PDCSAP_FLUX'][use].astype(float);s=d['SAP_FLUX'][use].astype(float)
 for n in range(round((t.min()-t0)/period),round((t.max()-t0)/period)+1):
  for tag in [0,.31]:
   ref=t0+period*(n+tag)
   X=(t-ref)*86400;m=abs(X)<10800;x=X[m]
   if any(np.sum((x>=v)&(x<v+1800))<10 for v in np.arange(-10800,10800,1800)):continue
   y=p[m];dt,depth,r,flux=fit(x,y,7770,1130)
   if tag:
    controls.append([sc,n,round(depth*100,5)]);continue
   sta=fit(x,s[m],7770,1130)[0];alt=fit(x,y,7920,1450)[0]
   events.append([sc,n,round(ref+2457000+dt/86400,8),round(dt,4),round(depth*100,5),round(r*100,5),round(sta,4),round(alt,4),len(x)])
   phase.extend(zip(x,flux,[sc]*len(x)))
events=[];controls=[];phase=[]
for i in ids():trials(i)
a=np.array(events);b=np.array(controls);x,y,sec=np.array(phase).T
train=a[:,0]<=69;hold=a[:,0]>=103
def line(m,k=3):return np.polyfit(a[m,1],a[m,k],1)
def report(m,k=3):
 f=line(m,k);return [period+f[0]/86400,med(a[hold,k]-np.polyval(f,a[hold,1]))]
def resamp(m):
 return np.concatenate([rng.choice(q,len(q)) for sc in np.unique(a[m,0]) if len(q:=np.where(m&(a[:,0]==sc))[0])])
def interval(z):return np.percentile(z,[16,84]).round(3).tolist()
def err():
 l=resamp(train);u=resamp(hold)
 return med(a[u,3]-np.polyval(line(l),a[u,1]))
intervals=interval([err() for _ in range(1800)])
rows=[]
for sc in np.unique(a[:,0]):
 sel=a[:,0]==sc;u=a[sel];v=b[b[:,0]==sc,2]
 fold=[]
 for z in range(-10500,10501,300):
  q=y[(sec==sc)&(abs(x-z)<150)]
  if len(q):fold.append([z,round(med(q)*100,4)])
 r=dict(sector=int(sc),n=len(u),sec=round(med(u[:,3]),2),ci=interval(np.median(rng.choice(u[:,3],(2000,len(u))),axis=1)),depth=round(med(u[:,4]),4),rms=round(med(u[:,5]),4),sap=round(med(u[:,6]),2),alt=round(med(u[:,7]),2),control=round(med(v),4),pred=round(med(np.polyval(line(train),u[:,1])),2))
 print(r)
 rows.append(dict(**r,fold=fold))
result=dict(rows=rows,fit=report(train),early=report(a[:,0]<=29),sap=report(train,6),shape=report(train,7),ci=intervals,n=len(a),off=len(b),depth=med(a[:,4]),null=med(b[:,2]),t0=t0+2457000,period=period,held=int(hold.sum()))
print({k:v for k,v in result.items() if k!='rows'})
Path('out/clock.json').write_text(json.dumps(result,allow_nan=False))
for name,header,body in [('events','sector cycle bjd_tdb sec depth_pct mad_pct sap_sec shape_sec samples',events),('control','sector cycle depth_pct',controls)]:
 with open('out/'+name+'.csv','w') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(body)
