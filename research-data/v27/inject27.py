"""Empirical footprint recovery, isolated trials on real 7119 SCI backgrounds."""
from astropy.io import fits
from astropy.wcs import WCS
from astropy.table import Table
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,map_coordinates
from pathlib import Path
from PIL import Image
import numpy as np,csv,json,sys,warnings
warnings.filterwarnings('ignore')
ra,dec=358.3124279167,22.102411111
rng=np.random.default_rng(27801)
xy=rng.uniform(-60,60,(12000,2));xy=xy[np.hypot(*xy.T)<60]
cc=np.cos(np.deg2rad(dec));out=Path('out')
y,x=np.indices((35,35))-17;r=np.hypot(x,y);sample=(r>9)&(r<16)
def prepare(a):
 t=Table.read('raw/'+a['id'].replace('i2d.fits','cat.ecsv'))
 h=fits.open('raw/'+a['id']+'.head');hdr=h[1].header;w=WCS(hdr)
 b=np.memmap('raw/'+a['id']+'.sci',mode='r',dtype='>f4',shape=(int(a['y1'])-int(a['y0']),h[1].shape[1]))
 def stamps(ra,dec):
  u,v=w.world_to_pixel_values(ra,dec);v-=int(a['y0'])
  i=np.rint(u).astype(int);j=np.rint(v).astype(int)
  ok=(i>=17)&(i<b.shape[1]-17)&(j>=17)&(j<b.shape[0]-17)
  result=np.full((len(u),35,35),np.nan,dtype='f4')
  result[ok]=b[j[ok,None,None]+y,i[ok,None,None]+x]*hdr['PIXAR_SR']*1e15
  return result,u-i,v-j
 q=t['sky_centroid'];u=(q.ra.deg-ra)*3600*cc;v=(q.dec.deg-dec)*3600
 nn=cKDTree(np.column_stack([u,v])).query(np.column_stack([u,v]),k=2)[0][:,1]
 use=(np.hypot(u,v)<85)&(t['aper_total_abmag']>20)&(t['aper_total_abmag']<24.7)&~np.array(t['is_extended'])&(nn>.75)
 s,dx,dy=stamps(q.ra.deg[use],q.dec.deg[use]);p=[];labels=[]
 for j,img in enumerate(s):
  if not np.isfinite(img).all():continue
  v=map_coordinates(img,[y+17+dy[j],x+17+dx[j]],order=3)-np.median(img[sample])
  f=v[r<=7].sum()
  if f>0 and .04<v[17,17]/f<.8:
   p.append(v/f);labels.append(int(t['label'][use][j]))
 print(a['filter'],len(labels),flush=True);assert len(p)>=4
 p=np.median(p,axis=0);p[r>7]=0;p/=p.sum()
 z,dx,dy=stamps(ra+xy[:,0]/3600/cc,dec+xy[:,1]/3600)
 return dict(psf=p,labels=labels,z=z,dx=dx,dy=dy,good=np.all(np.isfinite(z),axis=(1,2)))
models=[prepare(a) for a in csv.DictReader(open(sys.argv[1])) if a['read']=='SCI strip' and a['filter'] in ('F090W','F150W') and a['program']=='7119']
good=models[0]['good']&models[1]['good'];inner=np.hypot(*xy.T)<30
ids=np.concatenate([np.where(good&(inner==k))[0][:800] for k in [True,False]])
print('footprint',len(ids),sum(inner[ids]),flush=True)
def measure(d):
 z=d['z'][ids];dx=d['dx'][ids,None,None];dy=d['dy'][ids,None,None]
 model=map_coordinates(d['psf'],[y+17-dy,x+17-dx],order=3)
 # Linear filter lets each injection be tested separately without neighbors.
 smooth=lambda a:gaussian_filter(a,(0,.85,.85))
 a=smooth(z);b=smooth(model)
 base=np.median(a[:,sample],axis=1);sc=1.4826*np.median(abs(a[:,sample]-base[:,None]),axis=1)
 def find(mag,limit=5):
  f=10**((31.4-mag)/2.5) if mag>0 else 0
  peak=a[:,13:22,13:22]+f*b[:,13:22,13:22]
  j,i=np.unravel_index(peak.reshape(len(a),81).argmax(1),(9,9))
  return (np.hypot(i-4-dx[:,0,0],j-4-dy[:,0,0])<1.5)&(peak.max((1,2))>base+limit*sc)&(sc>0)
 return find
A,B=map(measure,models)
def summary(a,b):
 return [[int(q.sum()),int((a&q).sum()),int((b&q).sum()),int((a&b&q).sum())] for q in (inner[ids],~inner[ids])]
rows=[];runs=[]
for color in [0,.6]:
 for m in [25,26,27,27.5,28,28.5,29,29.5,30]:
  for limit in ([4,5,6] if color==0 else [5]):
   a=A(m,limit);b=B(m-color,limit);runs.append(a.astype('u1')+2*b)
   rows.append([color,m,limit,*summary(a,b)])
   if limit==5:print(rows[-1])
np.savez_compressed(out/'trials.npz',eastNorth=xy[ids],duals=np.array(runs,dtype='u1'),psf=np.array([d['psf'] for d in models]),blank=A(0).astype('u1')+2*B(0))
result=dict(rows=rows,blank=summary(A(0),B(0)),labels=[d['labels'] for d in models],ra=ra,dec=dec)
print('blank',result['blank'])
(out/'injection.json').write_text(json.dumps(result,allow_nan=False))
