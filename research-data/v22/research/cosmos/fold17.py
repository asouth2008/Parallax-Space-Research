from getplanet17 import *
from skynodes import *
def readlc():
 raw={};rows=[]
 for n,k in ids.items():
  for p in sorted(V.glob('kplr'+k+'*.fits')):
   with fits.open(p) as h:
    t=h[1].data;assert h[1].header['BJDREFI']==2454833
    q=h[0].header['QUARTER'];assert h[0].header['KEPLERID']==int(k)
    ok=(t['SAP_QUALITY']==0)&np.isfinite(t['PDCSAP_FLUX']+t['TIME'])
    raw[f't{n}_{q}']=t['TIME'][ok].astype('f8');raw[f'f{n}_{q}']=t['PDCSAP_FLUX'][ok].astype('f4')
    rows.append(dict(host='Kepler-'+str(n),kid=int(k),quarter=q,count=ok.sum(),url=(V/(p.name+'.url')).read_text(),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),crowdsap=h[1].header['CROWDSAP']))
 np.savez_compressed(V/'lc.npz',**raw);save('cluster_quarters',pd.DataFrame(rows))
def fold():
 b=pd.read_csv(R/'planets.csv');g=np.load(V/'lc.npz');d=pd.read_csv(R/'cluster_quarters.csv')
 out=[];stats=[];bins=[]
 for n in ids:
  host='Kepler-'+str(n);r=b[b.hostname==host].iloc[0]
  P=r.pl_orbper;T=r.pl_tranmid-2454833;w=r.pl_trandur/2
  for ctl in [-.25,0,.25]:
   h=[];f=[];ee=[];quarters=[];cycles=[]
   for q in d[d.host==host].quarter:
    t=g[f't{n}_{q}'];a=g[f'f{n}_{q}'].astype(float)
    j=np.rint((t-T)/P-ctl).astype(int)
    dt=(t-T-(j+ctl)*P)*24
    for i in np.unique(j):
     v=(i==j)&(abs(dt)<12);x=dt[v];y=a[v];use=abs(x)>4;inside=abs(x)<w*.8
     if min((x<-4).sum(),(x>4).sum())<8 or inside.sum()<4:continue
     for _ in range(3):
      z=(y/np.polyval(np.polyfit(x[use],y[use],1),x)-1)*1e6
      use&=abs(z)<6*np.median(abs(z[use]))
     depth=-z[inside].mean()
     out.append(dict(host=host,phase=ctl,quarter=q,cycle=i,t_bkjd=T+(i+ctl)*P,count=inside.sum(),ppm=depth))
     h.extend(x);f.extend(z);ee.append(depth);quarters.append(q);cycles.append(i)
   h=np.array(h);f=np.array(f);ee=np.array(ee);quarters=np.array(quarters)
   for i in range(-16,16):
    z=f[(h>=i/2)&(h<(i+1)/2)]
    bins.append(dict(host=host,phase=ctl,hour=i*.5+.25,ppm=z.mean(),se=z.std(ddof=1)/np.sqrt(len(z)),count=len(z)))
   rng=np.random.default_rng(1700+n)
   qs=np.unique(quarters);m=np.array([ee[quarters==q].sum() for q in qs]);num=np.array([(quarters==q).sum() for q in qs]);idx=rng.integers(len(qs),size=(4000,len(qs)))
   low,high=np.percentile(m[idx].sum(1)/num[idx].sum(1),[2.5,97.5])
   stats.append(dict(host=host,phase=ctl,events=len(ee),ppm=ee.mean(),lo=low,hi=high,odd=ee[np.array(cycles)%2==1].mean(),even=ee[np.array(cycles)%2==0].mean(),first=ee[quarters<=9].mean(),late=ee[quarters>9].mean()))
 return [pd.DataFrame(x) for x in (out,bins,stats)]
if __name__=='__main__':
 readlc()
 for k,t in zip(['cluster_events','cluster_phase','cluster_signal'],fold()):save(k,t)
 print(t.round(1).to_string(index=False))
