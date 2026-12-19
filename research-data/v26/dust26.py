"""Pair Roman field placements, colors, brightness and density controls. Retain independent repeats."""
from cyg26 import rows,fields,Path,np,json,digest
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
from scipy.ndimage import gaussian_filter
from PIL import Image
import pyarrow.parquet as pq
import warnings
warnings.filterwarnings('ignore',category=RuntimeWarning)
out=Path('out');pics=out/'figures';pics.mkdir(exist_ok=True,parents=True)
def mad(a):return 1.4826*np.nanmedian(abs(a-np.nanmedian(a)))
prod=[];tests=[];data={}
def add(k,name,more):
 r=byid[k]
 prod.append(dict(program=1089,detector=r['detector'],filter=r['optical_element'],context=r['crds_context'],pipeline=r['calibration_software_version'],ra=r['ra'],dec=r['dec'],filedate=r['filedate'],exp=r['effective_exposure_time'],**more))
def read(k):
 if k in data:return data[k]
 p=Path('raw',k+'_cat.parquet');t=pq.read_table(p,columns='label ra dec psf_flux psf_flux_err nn_distance psf_flags image_flags warning_flags image_flags2 is_extended'.split())
 a={x:t[x].to_numpy() for x in t.column_names}
 r=byid[k]
 add(k,p.name,dict(id=p.name,start=r['exposure_start_time'],end=r['exposure_end_time'],unit='nJy',created=t.schema.metadata[b'roman.meta.file_date'].decode(),url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+p.name,bytes=p.stat().st_size,sha256=digest(p)))
 m=(a['psf_flags']==0)&(a['warning_flags']==0)&((a['image_flags']&3)==0)&(a['image_flags2']==0)&~a['is_extended']&np.isfinite(a['ra']+a['dec']+a['psf_flux']+a['psf_flux_err'])&(a['psf_flux']>0)&(a['psf_flux_err']>0)
 data[k]={x:a[x][m] for x in a}
 return data[k]
def xy(a,ra,dec):return 3600*np.column_stack([(a['ra']-ra)*np.cos(np.deg2rad(dec)),a['dec']-dec])
def match(u,v,lim):
 d,j=cKDTree(v).query(u)
 return j,d,(d<lim)&(cKDTree(u).query(v)[1][j]==np.arange(len(u)))
def counterpart(k):return k.replace('3019_','4010_').replace('3026_','4003_').replace('f184','f213')
def compare(k):
 ra,dec=byid[k]['ra'],byid[k]['dec'];l=counterpart(k)
 a=read(k);b=read(l)
 u,v=xy(a,ra,dec),xy(b,ra,dec)
 i,d,ok=match(v,u,.09);_,_,fake=match(v+[2,0],u,.09)
 color=-2.5*np.log10(a['psf_flux'][i]/b['psf_flux'])
 mag=31.4-2.5*np.log10(b['psf_flux'])
 sn=a['psf_flux'][i]/a['psf_flux_err'][i]
 ref=(np.linalg.norm(v,axis=1)<165)&(b['psf_flux']/b['psf_flux_err']>20)&(mag>17)
 for tag,limit,nn,dist in [('standard',21.5,1,.09),('bright',20.5,1,.09),('isolated',21.5,1.5,.09),('tight',21.5,1,.05),('clean',21.5,1,.09)]:
  sel=ref&(mag<limit)&(b['nn_distance']>nn)
  m=sel&ok&(d<dist)&(sn>10)
  if tag=='clean':m&=(a['image_flags'][i]==0)&(b['image_flags']==0)
  tests.append(dict(tag=tag,obs=k,second=l,ra=ra,dec=dec,n=int(sel.sum()),paired=int(m.sum()),shift=int((fake&sel).sum()),pos=np.median(d[m]),color=float(np.median(color[m])),scatter=float(mad(color[m])),density=int(sel.sum())/(np.pi*(165/60)**2),red=int(np.sum(color[m]>.4))))
byid={r['fileSetName']:r for r in rows}
for k in sorted(byid):
 if k.endswith('f184'):compare(k)
fits=[];rng=np.random.default_rng(742)
for tag in dict.fromkeys(t['tag'] for t in tests):
 sel=[t for t in tests if t['tag']==tag];a,b,c=np.array([[t[k] for k in ['density','color','paired']] for t in sel]).T
 rho=spearmanr(a,b).statistic;loo=[spearmanr(np.delete(a,i),np.delete(b,i)).statistic for i in range(len(a))]
 row=dict(tag=tag,rho=rho,lo=min(loo),hi=max(loo),n=sum(t['n'] for t in sel),paired=sum(t['paired'] for t in sel),shift=sum(t['shift'] for t in sel))
 fits.append(row);print(row)
plates=[];checks=[]
for field,key in fields.items():
 ra,dec=map(float,field.split());keys=sorted(k for k,r in byid.items() if r['search_pos']==field and k.endswith('f184'))
 allsets=[];marks=[]
 for k in keys:
  a,b=read(k),read(counterpart(k));u,v=xy(a,ra,dec),xy(b,ra,dec);i,d,ok=match(v,u,.09)
  f,g=a['psf_flux'][i],b['psf_flux']
  sel=(np.abs(v).max(axis=1)<80)&(b['nn_distance']>1)&ok&(f/a['psf_flux_err'][i]>20)&(g/b['psf_flux_err']>20)
  allsets.append((v[sel],-2.5*np.log10(f[sel]/g[sel]),f[sel],g[sel],b['label'][sel]))
 for l in range(len(allsets)):
  for j in range(l):
   u,a,f,g,label=allsets[j];v,b,h,z,_=allsets[l]
   i,d,m=match(u,v,.09)
   dc=b[i[m]]-a[m]
   checks.append(dict(field=key,first=keys[j],second=keys[l],n=int(m.sum()),offset=np.median(d[m]),median=np.median(dc),scatter=mad(dc),f184=mad(-2.5*np.log10(h[i[m]]/f[m])),f213=mad(-2.5*np.log10(z[i[m]]/g[m]))))
   if l==1:
    for t in np.where(m)[0]:
     x,y=u[t];marks.append(dict(east=x,north=y,ra=ra+x/(3600*np.cos(np.deg2rad(dec))),dec=dec+y/3600,first=float(a[t]),second=float(b[i[t]]),id=int(label[t]),f184=float(f[t]),f213=float(g[t])))
 print(key,checks[-1])
 channels=[];coverage=[]
 for band in ['f184','f213']:
  stacks=[]
  for k in keys:
   n=k if band=='f184' else counterpart(k)
   f=np.load('raw/'+n+'.npz');z=f['z'];r=json.loads(str(f['meta']))
   r.update(unit='DN/s to MJy/sr');add(n,r['id'],r)
   z[f['mask']!=0]=np.nan
   stacks.append(z)
  med=np.nanmedian(stacks,axis=0)
  valid=np.isfinite(med);coverage.append(valid.mean())
  m=gaussian_filter(valid.astype(float),1.1);u=gaussian_filter(np.nan_to_num(med),1.1)/m
  u[m<.6]=np.nan
  u=np.clip(.07+.164*np.arcsinh((u-np.nanmedian(u))/(mad(u)*1.65)),0,1)
  channels.append(np.nan_to_num(u))
  Image.fromarray(np.uint8(channels[-1]*255)).resize((676,676),Image.Resampling.LANCZOS).save(pics/(key+band+'.jpg'),quality=89,optimize=True)
 a,b=channels;v=np.stack([b,(a+b)/2,a],axis=-1)
 Image.fromarray(np.uint8(v*255)).resize((676,676),Image.Resampling.LANCZOS).save(pics/(key+'color.jpg'),quality=89,optimize=True)
 plates.append(dict(field=key,ra=ra,dec=dec,ids=keys,coverage=coverage,marks=marks))
print('marks',[len(t['marks']) for t in plates])
(out/'cygnus.json').write_text(json.dumps(dict(products=prod,tests=tests,fits=fits,plates=plates,checks=checks),default=float,allow_nan=False))
