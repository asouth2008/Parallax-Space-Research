from score_sun import *
import hashlib
rr=[];tiles=[];files=[]
for fp in sorted(Path('par').glob('202612*1024_HMII.jpg')):
 stamp=fp.name[:15];t=Time(datetime.strptime(stamp,'%Y%m%d_%H%M%S'))
 split='initial' if stamp in {r['stamp'] for r in frames} else 'check'
 for scale in [1,4]:
  path=Path(str(fp).replace('1024_',str(scale*1024)+'_'))
  img=cv2.imread(str(path),0)
  files.append(dict(stamp=stamp,scale=scale,url=path.with_suffix('.jpg.url').read_text(),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
  if scale==1:
   p=max(cv2.findContours(np.uint8(img>20),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
   (cx,cy),(w,h),_=cv2.fitEllipse(p);R=(w+h)/4
  for lab in ['Dec A','Dec B']:
   px,py=np.array([cx,cy])+R*projection(t,lab)
   # Work in 1024-based pixel units and allow for center half-pixel offsets.
   u0,v0=(np.array([px,py])+.5)*scale-.5
   x0,y0=round(u0)-25*scale,round(v0)-int(18.5*scale)
   tile=img[y0:y0+37*scale,x0:x0+50*scale]
   tiles.append(dict(stamp=stamp,track=lab,scale=scale,x0=x0,y0=y0,png='data:image/png;base64,'+base64.b64encode(cv2.imencode('.png',tile)[1]).decode()))
   im=cv2.GaussianBlur(tile,(5,5),1.2) if scale==4 else tile
   for k in [.35,.45,.55]:
    n,_,st,ct=cv2.connectedComponentsWithStats(np.uint8(im<np.median(im)*k))
    idx=np.where((st[:,4]>=max(1,round(10*(scale/4)**2)))&(np.arange(n)>0))[0]
    pos=(ct[idx]+[x0+.5,y0+.5])/scale-.5
    dst=np.linalg.norm(pos-[px,py],axis=1)
    count=(dst<=7).sum()
    if len(dst):i=np.argmin(dst);dx,dy=pos[i];dist=dst[i];area=st[idx[i],4]/scale**2
    else:dx=dy=dist=area=None
    rr.append(dict(stamp=stamp,track=lab,subset=split,scale=scale,threshold=k,pred_x=px,pred_y=py,x=dx,y=dy,separation=dist,area=area,inside=count,unique=int(count==1)))
q=pd.DataFrame(rr);q.to_csv('records/core_tests.csv',index=False);pd.DataFrame(files).to_csv('records/solar_sources.csv',index=False)
print(q.query('subset=="check"').groupby(['track','threshold','scale']).agg(matches=('unique','sum'),median=('separation','median'),max=('separation','max')).round(2))
print(q.query('track=="Dec A" and threshold==.35 and scale==4')[['stamp','subset','separation','inside']].round(2))
(P/'coretests').write_text(json.dumps(dict(measurements=json.loads(q.to_json(orient='records',double_precision=5)),tiles=tiles),separators=(',',':')))
