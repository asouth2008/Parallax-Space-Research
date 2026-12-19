"""Post-selection checks of NIRSpec line systems and grating joins."""
from pathlib import Path
import numpy as np,json,hashlib
from astropy.io import fits
from astropy.time import Time
from astropy.cosmology import Planck18,FlatLambdaCDM
P=Path
out=P('out');out.mkdir(exist_ok=True)
survey={r['obs_id']:r for r in json.load(open('spec25.json'))['data']}
def read(p):
 with fits.open(p) as f:
  h=f[0].header;a=f[1].header;d=f[1].data
  assert a['TUNIT2']=='Jy' and a['TUNIT1']=='um'
  x,y,e=d['WAVELENGTH'].astype(float),d['FLUX']*1e6,d['FLUX_ERROR']*1e6
  ok=np.isfinite(x+y+e)&(e>0)&((d['DQ']&1)==0)
  rec=survey[p.name[:-9]]
  row=dict(id=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,program=h['PROGRAM'],start=h['DATE-BEG'],end=h['DATE-END'],created=h['DATE'],release=Time(rec['t_obs_release'],format='mjd').isot,filter=rec['filters'],pipeline=h['CAL_VER'],context=h['CRDS_CTX'],ra=a.get('SRCRA',h['TARG_RA']),dec=a.get('SRCDEC',h['TARG_DEC']),source=a.get('SRCNAME',rec['target_name']),type=a.get('SRCTYPE',''),good=int(ok.sum()),url='https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name='+p.name)
  return row,x[ok],y[ok].astype(float),e[ok].astype(float)
def save(p,data):(out/p).write_text(json.dumps(data,default=float,allow_nan=False,separators=(',',':'),sort_keys=True))
rng=np.random.default_rng(2501);C=299792.458
def mad(v):return 1.4826*np.median(abs(v-np.median(v)))
def line(x,y,e,center,half=.0055):
 region=abs(x-center)<=half
 sky=(abs(x-center)>.010)&(abs(x-center)<.023)
 if region.sum()<4 or sky.sum()<6:return None
 a=x[region];b=y[region];s=e[region];base=np.median(y[sky]);scatter=mad(y[sky]);w=np.gradient(a)*C*1e9/(a*a)*1e-29
 signal=(b-base)*w;flux=signal.sum()
 noise=np.hypot(np.linalg.norm(s*w),1.253*scatter/np.sqrt(sky.sum())*w.sum())
 mc=rng.normal(b,s,(400,len(a)))-rng.normal(base,1.253*scatter/np.sqrt(sky.sum()),(400,1))
 centers=np.sum(mc*w*a,axis=1)/np.sum(mc*w,axis=1)
 cen=np.average(a,weights=signal)
 return dict(center=cen,cErr=(np.percentile(centers,84)-np.percentile(centers,16))/2,flux=flux,sigma=noise,sn=flux/noise,baseline=base,npix=int(region.sum()),samples=[[float(z),float(v),float(t)] for z,v,t in zip(x,y,e) if abs(z-center)<.025])
def continuum(x,y,e,lo,hi):
 m=(x>lo)&(x<hi)
 if m.sum()<5:return None
 return dict(lo=lo,hi=hi,n=int(m.sum()),med=np.median(y[m]),scatter=mad(y[m]),formal=np.median(e[m]))
anchors={12630:3.056,19346:3.599,533583:3.869}
rest=dict(O3=.500824,Oweak=.4960295,Hb=.486268,Ha=.656461)
products=[];galaxies=[];others=[];arrays={};sn=[]
for p in sorted(P('raw').glob('jw*x1d.fits')):
 r,x,y,e=read(p);products.append(r)
 prog=int(r['program'])
 if prog==5718:
  num=int(p.name.split('_')[1][1:])
  if num not in anchors:continue
  seed=anchors[num];obj=dict(key=num,id=p.name,ra=r['ra'],dec=r['dec'])
  strong=line(x,y,e,seed);z=strong['center']/rest['O3']-1
  dist=Planck18.luminosity_distance(z)
  obj.update(z=z,zErr=strong['cErr']/rest['O3'],age=Planck18.age(z).value,lookback=Planck18.lookback_time(z).value,pc=Planck18.comoving_distance(z).value*1e6,dl=dist.value,scale=Planck18.kpc_proper_per_arcmin(z).value/60,lum=strong['flux']*4*np.pi*dist.to('cm').value**2,ageAlt=FlatLambdaCDM(H0=70,Om0=.30).age(z).value,lines={})
  for tag,w in rest.items():
   pred=w*(1+z)
   m=line(x,y,e,pred)
   if m is None:continue
   m.update(pred=pred,dv=C*(m['center']/pred-1),zLine=m['center']/w-1)
   m['widthTrials']=[(line(x,y,e,pred,h) or {}).get('flux') for h in (.0045,.007)]
   m['shiftSN']=[(line(x,y,e,pred+h) or {}).get('sn') for h in (-.014,.014)]
   obj['lines'][tag]=m
  galaxies.append(obj)
  arrays[str(num)]=np.array([x,y,e])
 elif prog in [16613,9294,12786]:
  if prog==16613:sn.append((r,x,y,e))
  if prog==12786 and 't002' in p.name:continue
  edges=np.arange(np.floor(x.min()*10)/10,np.ceil(x.max()*10)/10+.001,.05 if prog!=12786 else .2)
  bins=[continuum(x,y,e,a,b) for a,b in zip(edges,edges[1:])]
  others.append(dict(id=p.name,bins=list(filter(bool,bins))))
  arrays[p.name.split('_')[0]+'_'+r['filter'].split(';')[-1]]=np.array([x,y,e])
joins=[]
for (r,x,y,e),(s,a,b,c) in zip(sn,sn[1:]):
 lo=max(min(x),min(a))+.008;hi=min(max(x),max(a))-.008
 g=(x>lo)&(x<hi);h=(a>lo)&(a<hi)
 v=y[g]/np.interp(x[g],a[h],b[h])
 joins.append(dict(short=r['id'],long=s['id'],lo=lo,hi=hi,n=len(v),ratio=np.median(v),scatter=mad(v)))
save('sky.json',dict(products=products,rest=rest,galaxies=galaxies,others=others,joins=joins))
np.savez_compressed(out/'spectra.npz',**arrays)
for q in galaxies:print(q['key'],q['z'],q['zErr'],q['age'],q['scale'],q['lum'],[(k,round(v['sn'],2),round(v['dv']),round(v['flux']*1e18,3))for k,v in q['lines'].items()])
print(joins)
