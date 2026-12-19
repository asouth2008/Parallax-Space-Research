from parstars import *
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import get_body_barycentric
from astropy.stats import mad_std
import cv2,hashlib,warnings
warnings.filterwarnings('ignore')
cat=a.set_index('id');meta=[];meas=[];pairs=[];data=[];controls=[];allpts={}
from scipy.spatial.distance import cdist
def cutfield(path):
 img,h=fits.getdata(path,header=True);img=img.astype('f')
 w=WCS(h);t=Time(h['DATE-OBS'][:10].replace('/','-')+'T12:00')
 return img,h,w,t
def predict(row,t):
 base=basis(row.ra,row.dec);dt=t.jyear-row.epoch
 p=np.array([row.d,0,0])+np.array([row.rv,4.74047046*row.d*row.pmRA*.001,4.74047046*row.d*row.pmDec*.001])*dt*1.022712165e-6
 q=p@base-get_body_barycentric('earth',t).xyz.to_value(u.pc)
 return SkyCoord(x=q[0],y=q[1],z=q[2],representation_type='cartesian').icrs
def photo(img,med,sigma):
 v=np.clip((img-med)/sigma,-2,None)
 v=np.clip(14+51*np.arcsinh(v*.43),0,255).astype('uint8')
 return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',v,[cv2.IMWRITE_JPEG_QUALITY,84])[1]).decode()
def extract(img,med,std,thresh):
 BW=np.uint8(img>min(med+thresh*std,med+.82*(img.max()-med)))
 n,labels,stats,xy=cv2.connectedComponentsWithStats(BW)
 ok=(np.arange(n)>0)&(stats[:,4]>=5)
 return np.c_[xy[ok],stats[ok,4]]
names={4449:'Barnard’s Star',723:'Teegarden’s Star',2674:'Wolf 359',2914:'Groombridge 1830',5217:'61 Cygni A',5218:'61 Cygni B',3591:'Proxima Centauri',1304:'Kapteyn’s Star',5688:'GJ 887'}
for k in [4449,2674,723,2914,5217,3591,1304,5688]:
 files=['st0','st2','st1','DSS2-infrared'] if k==4449 else [str(k)+'_'+str(j) for j in [0,1,2] if (fp0:=Path('par/'+str(k)+'_'+str(j)+'.fits')).is_file() and fp0.stat().st_size>4000]
 fields=sorted([(f,*cutfield(Path('par/'+f+'.fits'))) for f in files],key=lambda v:v[-1].jd)
 ids=[5217,5218] if k==5217 else [k]
 center=SkyCoord(*fields[0][3].pixel_to_world_values(*((np.array(fields[0][1].shape[::-1])-1)*.5)),unit='deg')
 sc=1.5 if k==4449 else 1.18;size=632
 grid=WCS(naxis=2);grid.wcs.crpix=[size/2+.5]*2;grid.wcs.crval=[center.ra.deg,center.dec.deg];grid.wcs.cdelt=[-sc/3600,sc/3600];grid.wcs.ctype=['RA---TAN','DEC--TAN']
 yy,xx=np.indices((size,size));radec=grid.pixel_to_world_values(xx,yy)
 eps=[];trees=[];valid_grid=[]
 for f,img,h,w,t in fields:
  fp=Path('par/'+f+'.fits')
  meta.append(dict(key=f,star=k,plate=h.get('PLATEID'),plate_name=h.get('PLTLABEL'),header_time=h['DATE-OBS'],jyear=t.jyear,band=h.get('BANDPASS'),url=fp.with_suffix('.fits.url').read_text(),sha256=hashlib.sha256(fp.read_bytes()).hexdigest(),center_ra=center.ra.deg,center_dec=center.dec.deg,arcsec_px=sc))
  x,y=w.world_to_pixel_values(*radec)
  u0=cv2.remap(img,x.astype('f'),y.astype('f'),cv2.INTER_LINEAR)
  valid_grid.append(u0>0)
  med=np.median(img);std=mad_std(img);assert std>0
  eps.append(dict(key=f,year=t.jyear,date=t.isot[:10],image=photo(u0,med,std)))
  for threshold in [4,7,12]:
   pts=extract(u0,med,std,threshold)
   print(f,threshold,len(pts),med,std,u0.max(),flush=True)
   allpts[f,threshold]=pts
   if threshold==7:trees.append(pts)
   for id in ids:
    star=cat.loc[id];q=predict(star,t);cx,cy=grid.world_to_pixel_values(q.spherical.lon.deg,q.spherical.lat.deg)
    dist=np.hypot(pts[:,0]-cx,pts[:,1]-cy)
    j=dist.argmin();x0,y0,area=pts[j];err=dist[j]*sc
    meas.append(dict(key=f,id=id,threshold=threshold,jyear=t.jyear,px=float(cx),py=float(cy),x=x0,y=y0,area=area,residual_as=err,accepted=int(err<8)))
 # Compare first and last plates after subtracting median displacement of reciprocal field matches.
 for epoch in range(1,len(trees)):
  u0,v=trees[0],trees[epoch];D=cdist(u0[:,:2],v[:,:2]);j=D.argmin(1);idx=np.arange(len(j))
  good=(D.argmin(0)[j]==idx)&(D[idx,j]*sc<4)&(u0[:,2]>=9)&(v[j,2]>=9)&(u0[:,2]<500)&(v[j,2]<500)
  delta=(v[j[good],:2]-u0[good,:2])*sc
  shift=np.median(delta,axis=0) if len(delta)>4 else np.array([0,0])
  controls.append(dict(early=eps[0]['key'],late=eps[epoch]['key'],n=len(delta),dx=shift[0],dy=shift[1],scatter=np.median(np.linalg.norm(delta-shift,axis=1))))
  for id in ids:
   for threshold in [4,7,12]:
    r=[o for o in meas if o['id']==id and o['threshold']==threshold];s1,s2=r[0],r[epoch]
    dt=s2['jyear']-s1['jyear']
    diff=lambda x,y:np.array([s2[x]-s1[x],s2[y]-s1[y]])*sc
    obs=diff('x','y')-shift;model=diff('px','py')
    # Translate the whole predicted track across the common field, preserving its length and angle.
    rng=np.random.default_rng(70000+id+epoch*10000)
    start=np.array([s1['px'],s1['py']]);end=start+model/sc
    offsets=rng.uniform(10-np.minimum(start,end),size-11-np.maximum(start,end),(26000,2))
    keep=np.linalg.norm(offsets,axis=1)*sc>=30
    for xy0,index in [(start,0),(end,epoch)]:
     xx0,yy0=np.rint(xy0+offsets).astype(int).T;keep &= valid_grid[index][yy0,xx0]
    offsets=offsets[keep][:10000];assert len(offsets)==10000
    # Reuse the detections at the chosen threshold including all blended or saturated sources.
    targets=[]
    for key,ctr in [(s1['key'],start),(s2['key'],end)]:
     pts=allpts[key,threshold][:,:2]
     dd,ii=cKDTree(pts).query(ctr+offsets)
     targets.append((dd*sc,pts[ii]))
    hit=(targets[0][0]<8)&(targets[1][0]<8)
    dif=np.linalg.norm((targets[1][1]-targets[0][1])*sc-shift-model,axis=1)
    pairs.append(dict(trials=len(hit),both8=int(hit.sum()),both8_vec2=int((hit&(dif<=2)).sum()),id=id,early=s1['key'],late=s2['key'],threshold=threshold,baseline=dt,n=len(delta),west=obs[0],north=obs[1],rate=np.linalg.norm(obs)/dt,predicted=np.linalg.norm(model)/dt,offset=np.linalg.norm(obs-model),accepted=int(s1['accepted'] and s2['accepted'] and len(delta)>4)))
 data.append(dict(rows=ids,scale=sc,frames=eps))
for n,v in [('plate_sources',meta),('plate_centers',meas),('plate_baselines',pairs),('plate_registration',controls)]:save(n,pd.DataFrame(v))
q=pd.DataFrame(meas);print(q.query('threshold==7')[['key','id','x','y','area','residual_as','accepted']].round(2).to_string(index=False))
r=pd.DataFrame(pairs);print(r.query('threshold==7').groupby('id').tail(1).round(4).to_string(index=False))
for v in data:pack('blink'+str(v['rows'][0]),v)
pack('astrometry',dict(names=names,positions=meas,pairs=pairs,controls=controls))
