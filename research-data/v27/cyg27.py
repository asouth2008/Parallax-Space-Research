"""One owner per sky position. Project along fixed axes for each small patch."""
import numpy as np,json,csv,sys,warnings
from pathlib import Path
import pyarrow.parquet as pq
from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
from scipy.spatial import ConvexHull
warnings.filterwarnings("ignore",category=RuntimeWarning)
data={};out=Path('out');rng=np.random.default_rng(276)
byid={r['fileSetName']:r for r in json.load(open('foot.json'))['results']}
def read(k):
 if k in data:return data[k]
 p=Path('raw',k+'_cat.parquet');t=pq.read_table(p,columns='label ra dec psf_flux psf_flux_err nn_distance psf_flags image_flags warning_flags image_flags2 is_extended'.split())
 a={x:t[x].to_numpy() for x in t.column_names}
 r=byid[k]

 m=(a['psf_flags']==0)&(a['warning_flags']==0)&((a['image_flags']&3)==0)&(a['image_flags2']==0)&~a['is_extended']&np.isfinite(a['ra']+a['dec']+a['psf_flux']+a['psf_flux_err'])&(a['psf_flux']>0)&(a['psf_flux_err']>0)
 data[k]={x:a[x][m] for x in a}
 return data[k]
def xy(a,ra,dec):return 3600*np.column_stack([(a['ra']-ra)*np.cos(np.deg2rad(dec)),a['dec']-dec])
def match(u,v,lim):
 d,j=cKDTree(v).query(u)
 return j,d,(d<lim)&(cKDTree(u).query(v)[1][j]==np.arange(len(u)))
def counterpart(k):return k.replace('3019_','4010_').replace('3026_','4003_').replace('f184','f213')

def young():
 lines=[s.split() for i in '27' for s in open('raw/t'+i) if s[:19].isdigit()]
 return np.array([[(int(h)+int(m)/60+float(s)/3600)*15,int(d)+int(n)/60+float(f)/3600] for _,h,m,s,d,n,f,*other in lines])
def pair(k,index):
 a,b=read(k),read(counterpart(k))
 v=xy(b,ra,dec);i,d,ok=match(v,xy(a,ra,dec),.09)
 f,g=a['psf_flux'][i],b['psf_flux']
 col=-2.5*np.log10(f/g);mag=31.4-2.5*np.log10(g)
 m=ok&(b['nn_distance']>1)&(f/a['psf_flux_err'][i]>10)&(g/b['psf_flux_err']>20)&(mag<21.5)&(mag>12)
 j=np.where(m)[0];keep=owner(v[j])==index
 j=j[keep]
 return np.column_stack([v[j],mag[j],col[j],b['label'][j],j*0+index])
def poly(k):
 a=np.array(byid[k]['s_region'].split()[2:],float).reshape(-1,2)
 return (a-[ra,dec])*scale
def owner(u):
 o=np.full(len(u),-1);best=np.full(len(u),2.)
 for j,h in enumerate(hulls):
  dist=np.full(len(u),1e6)
  for x,y,w in h:dist=np.minimum(dist,-(x*u[:,0]+y*u[:,1]+w))
  ok=dist>best;o[ok]=j;best[ok]=dist[ok]
 return o
def cells(u):
 i=np.floor(u/120).astype(int)
 return (i[:,0]+20)*100+i[:,1]+20
def div(i):return (int(i)//100-20,int(i)%100-20)
def err(v,c):
 z=np.unique(c)
 if len(z)<3:return []
 groups=[v[c==i] for i in z]
 f=[np.median(np.concatenate([groups[i] for i in t])) for t in rng.integers(0,len(z),(1000,len(z)))]
 return np.percentile(f,[16,84]).round(4).tolist()
def calc(t):
 g=t['g'];ext=t['ext'];T=t['teff'];L=t['logg'];lo=t['lo'];hi=t['hi'];dm=t['d']
 good=(t['ruwe']<1.4)&(t['flags']<8)&(t['err_ext']<.2)&np.isfinite(dm+ext+T+g+L+hi+lo)
 print(key,'XP',sum(good),'young',sum(ys),sum(ys&good),'matched',sum(ism&good))
 results=[]
 for mode in ['all','omit','tight','median','IR']:
  f=good.copy()
  if mode=='omit':f&=~ys
  if mode=='tight':f&=(t['conf']>.5)&(t['err_ext']<.08)
  if mode=='IR':f&=ism
  for a,b in [(0,650),(650,950),(950,2000),(2000,5000)]:
   ok=(dm>=a)&(dm<b) if mode=='median' else (lo>=a)&(hi<b)
   m=f&ok;n=int(m.sum())
   if n:results.append(dict(mode=mode,lo=a,hi=b,n=n,cells=len(np.unique(cell[m])),dust=round(np.median(ext[m]),4),ci=err(ext[m],cell[m]),g=round(np.median(g[m]),2),teff=round(np.median(T[m])),young=int(ys[m].sum()),ir=int(ism[m].sum())))
 print([r for r in results if r['mode']=='all'])
 pairs=[]
 for aa,bb in [(0,1),(1,2),(0,2)]:
  for mode in ['Tg','TgG','omit','conf']:
   ok=good&(~ys if mode=='omit' else True)&((t['conf']>.5) if mode=='conf' else True)
   bins=[np.where(ok&(lo>=a)&(hi<b))[0] for a,b in [(0,650),(650,950),(950,2000)]]
   a,b=bins[aa],bins[bb]
   diff=lambda x:abs(x[a,None]-x[b])
   cost=np.maximum(diff(T)/450,diff(L)/.55)
   if mode!='Tg':cost=np.maximum(cost,diff(g)/1.25)
   used=set();sample=[]
   for j in cost.argsort(axis=None):
    l,r=np.unravel_index(j,cost.shape)
    if cost[l,r]>1:break
    x,y=a[l],b[r]
    if x in used or y in used:continue
    used.update((x,y));sample.append([x,y])
   if sample:
    x,y=np.array(sample).T;dd=ext[y]-ext[x]
    pairs.append(dict(mode=mode,a=aa,b=bb,n=len(x),dg=round(np.median(g[y]-g[x]),2),delta=round(np.median(dd),4),ci=err(dd,cell[y]),positive=int((dd>0).sum())))
 print(pairs)
 return results,pairs,good
def optical():
 global t,ys,ism,cell
 t=np.genfromtxt('raw/'+key+'40.csv',delimiter=',',names=True,dtype=None,encoding='utf-8')
 static=xy(t,ra,dec)
 pm=np.stack([t['pmra'],t['pmdec']],axis=1)
 mov=static+np.nan_to_num(pm)*.010963
 ok=owner(mov)>=0;t=t[ok];static=static[ok];mov=mov[ok];cell=cells(mov)
 ys=cKDTree((young()-[ra,dec])*scale).query(static)[0]<.32
 ism=[];sel=[];stats=[]
 for tag,u in [('live',mov),('static',static),('left',mov-[2,0]),('right',mov+[2,0])]:
  j,d,m=match(u,ir[:,:2],.15)
  stats.append([tag,len(t),int(m.sum()),int((m&(d<.08)).sum()),round(np.median(d[m]),4) if m.any() else None])
  im=np.zeros(len(ir),bool);im[j[m]]=True;sel.append(im)
  if tag=='live':
   ism=m;ix=j;dist=d
   which=dict(zip(j[m],np.where(m)[0]))
 print(stats)
 results,pairs,good=calc(t)
 raw=[]
 for l,k in enumerate(keys):
  p=pq.read_table('raw/'+counterpart(k)+'_cat.parquet',columns='ra dec image_flags warning_flags psf_flags label'.split())
  a={z:p[z].to_numpy() for z in p.column_names}
  v=xy(a,ra,dec);o=(owner(v)==l)&np.isfinite(v.sum(1))
  raw.append(np.column_stack([v[o],a['image_flags'][o],a['warning_flags'][o],a['psf_flags'][o],a['label'][o],o[o]*l]))
 raw=np.vstack(raw)
 iraw,sepraw,rawhit=match(mov,raw[:,:2],.15)
 shift=sum(match(mov[good]+[2,0],raw[:,:2],.15)[2])
 samples=raw[iraw[rawhit&good]]
 audit=[len(samples),int(shift),int(np.sum((samples[:,2].astype(int)&3)>0)),int(np.sum(samples[:,3]!=0)),int(np.sum(samples[:,4]!=0))]
 print('raw',audit)
 for l,r in enumerate(ir):
  if not sel[0][l]:continue
  n=which[l]
  reg.writerow([key,keys[int(r[5])],int(r[4]),round(r[0],4),round(r[1],4),round(r[2],4),round(r[3],4),str(t['source_id'][n]),round(dist[n],5),round(t['g'][n],4)])
 ip=np.array([[float(v) for v in l.split()[:10]] for l in open('raw/'+key+'.tsv') if l[0].isdigit()])
 coord=SkyCoord(t['ra'],t['dec'],unit='deg').galactic
 q=np.full(len(t),-1)
 for i,(_,_,l,r,b,h,trust,*more) in enumerate(ip):
  q[(coord.l.deg>=l)&(coord.l.deg<r)&(coord.b.deg>=b)&(coord.b.deg<h)&(trust>=3000)]=i
 comparison=[]
 for k,a,b in [(7,750,1250),(8,2400,3600)]:
  use=good&(q>=0)&(t['d']>a)&(t['d']<b)
  vv=np.unique(q[use]);vv=vv[[np.sum(use&(q==i))>=2 for i in vv]] if len(vv) else vv
  xp=np.array([np.median(t['ext'][use&(q==i)]) for i in vv])
  val=ip[vv,k]
  comparison.append([a,b,int(use.sum()),len(vv),round(np.median(val),3) if len(vv) else None,round(spearmanr(val,xp).statistic,3) if len(vv)>=4 else None])
 print('iphas',comparison)
 for n in np.where(good)[0]:
  i=ix[n];r=ir[i]
  writer.writerow([key,str(t['source_id'][n]),*['%.8g'%t[k][n] if k not in ['ra','dec'] else '%.9f'%t[k][n] for k in 'ra dec pmra pmdec g d lo hi teff logg ext err_ext flags conf ruwe'.split()],int(cell[n]),int(ys[n]),int(q[n]),*([keys[int(raw[iraw[n],6])],int(raw[iraw[n],5]),round(sepraw[n],4),int(raw[iraw[n],2]),int(raw[iraw[n],3]),int(raw[iraw[n],4])] if rawhit[n] else ['']*6)])
 for row in ip:iw.writerow([key,*row])
 frac=[]
 for a,b in [(12,17),(17,19),(19,20),(20,21.5)]:
  for c,e in [(-9,.2),(.2,.4),(.4,9)]:
   cut=(ir[:,2]>=a)&(ir[:,2]<b)&(ir[:,3]>=c)&(ir[:,3]<e)
   frac.append([a,b,c,e,int(cut.sum()),*[int((cut&m).sum()) for m in sel]])
 print(frac)
 return dict(audit=audit,count=len(ir),match=stats,slices=results,pairs=pairs,ip= comparison,frac=frac,xp=int(good.sum()),young=int(ys.sum()),raw=len(t))
def run():
 global keys,hulls,scale,ir,ra,dec,key
 fields={}
 for key,ra,dec in [('E',314.55,43.79),('W',312.83,44.266)]:
  keys=sorted(k for k,v in byid.items() if k.endswith('f184') and (v['ra']>314)==(key=='E'))
  scale=np.array([np.cos(np.deg2rad(dec))*3600,3600])
  hulls=[np.vstack([ConvexHull(poly(j)).equations for j in (k,counterpart(k))]) for k in keys]
  ir=np.vstack([pair(k,j) for j,k in enumerate(keys)])
  a=cKDTree(ir[:,:2]).query_pairs(.10,output_type='ndarray');ir=np.delete(ir,np.unique(a[:,1]),axis=0)
  print(key,len(ir),'dups',len(a))
  grid=np.arange(-1450,1450,2)+1
  u=np.stack(np.meshgrid(grid,grid),axis=-1).reshape(-1,2);inside=owner(u)>=0
  codes,counts=np.unique(cells(u[inside]),return_counts=True)
  ic=cells(ir);m=(ir[:,2]>17)
  maps=[]
  for i,n in zip(codes,counts):
   x,y=div(i);use=(ic==i)&m
   if use.any():maps.append([int(i),x*120+60,y*120+60,int(n),int(use.sum()),round(np.median(ir[use,3]),4)])
  full=[r for r in maps if r[3]>=3420]
  def rank(z):return round(spearmanr([r[4]/r[3] for r in z],[r[5] for r in z]).statistic,3) if len(z)>3 else None
  bright=[[*r[:4],int(np.sum((ic==r[0])&m&(ir[:,2]<20.5))),float(np.median(ir[(ic==r[0])&m&(ir[:,2]<20.5),3]))] for r in full]
  print('cells',len(full),rank(full))
  fields[key]=dict(ra=ra,dec=dec,bright=rank(bright),rank=rank(full),area=round(inside.sum()/900,2),full=len(full),cells=maps,outlines={k:poly(k).round(4).tolist() for k in keys},**optical())
 (out/'cyg.json').write_text(json.dumps(fields,allow_nan=False,default=float))
with open(out/'stars.csv','w') as fp,open(out/'iphas.csv','w') as fi,open(out/'registered.csv','w') as fr:
 reg=csv.writer(fr);reg.writerow('field first label213 x y m213 color source sep g'.split())
 writer=csv.writer(fp);writer.writerow('field source ra dec pmra pmdec g pc lo hi teff logg ext err flags confidence ruwe cell young voxel first raw213 sep image_flags warning_flags psf_flags'.split())
 iw=csv.writer(fi);iw.writerow('field glon glat lmin lmax bmin bmax trust a1 a3 a10'.split())
 run()
