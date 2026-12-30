"""Additional controls following visual inspection. No refit on northern CO."""
from echo31 import *
from lanes31 import centres
from returns31 import ap
def confirm():
 d=json.load(open(O/'light.json'));k=np.load(R/'acache.npz');out=[]
 # Last interval already inspected. Test transfer of empirical speed with independent short-band stars.
 s=[t for t in d['scores'] if t['scale']==13]
 rate=np.median([r['peak']/r['days']for r in s[:3]])
 i=s[-1];L=rate*i['days']
 m=k['mask'];a,b=k['A'][-2:]
 for mask in [m,maximum_filter(m,7)]:
  def hp(a):
   z=np.where(mask,np.nan,a)
   q=smooth(z,1.3,.85)-smooth(z,13,.4)
   return np.clip(q,-5*mad(q),5*mad(q))
  u,v=hp(a),hp(b)
  pred=offset(v,L)
  ox,oy=axis;axis[:]=[-oy,ox];side=offset(v,L);side2=offset(v,-L);axis[:]=[ox,oy]
  vv=[v,pred,offset(v,-L),side,side2,offset(v,i['pred'])]
  good=np.isfinite(np.sum(vv,0));u[~good]=np.nan
  for y in range(40,660,155):
   for x in range(40,660,155):
    sl=np.s_[y:y+155,x:x+155];r=[corr(u[sl],q[sl]) for q in vv]
    out.append(dict(mask='base' if mask is m else 'wide',x=x,y=y,n=np.isfinite(u[sl]).sum(),fixed=r[0],transfer=r[1],reverse=r[2],side=r[3],side2=r[4],sheet=r[5]))
  p=np.array([[r[n] for n in ['fixed','transfer','reverse','side','side2','sheet']] for r in out[-16:]])
  print('echo',L,np.nanmedian(p,0),np.sum(p[:,1]>p[:,0]),np.sum(p[:,1]>np.max(p[:,[0,2,3,4,5]],1)),np.isfinite(p[:,1]).sum())
 table('direction.csv',out)
 # Same-payload difference map. Show the aligned comparison magnified.
 q=np.where(m,np.nan,b-a);v=np.tanh(np.nan_to_num(q)/(4*mad(q)))
 Image.fromarray(np.uint8(255*np.clip(.04+np.maximum(v,0)[:,:,None]*[1,.64,.23]+np.maximum(-v,0)[:,:,None]*[.18,.76,1],0,1))).resize((480,480),Image.Resampling.LANCZOS).save(O/'figures'/'change.webp',quality=84)
 def frame(z):return np.clip(np.arcsinh(np.nan_to_num(z)/np.nanpercentile(z,90)*4)/2.2,0,1)
 for k1,z in [('old',a),('new',b)]:
  z=z[210:410,250:450];t=frame(z);pic1=Image.fromarray(np.uint8(255*np.stack([t,t**1.2,t**1.6],-1)));pic1.save(O/'figures'/('detail'+k1+'.webp'),quality=92)
def control():
 rows=[]
 for t in 'mn':
  a=np.genfromtxt(O/(t+'line.csv'),delimiter=',',names=True)
  # common support all three translations on grid. North offsets of +4.56 and -4.56 arcsec.
  xy=np.c_[a['east'],a['north']];d=cKDTree(xy)
  ix=[d.query(xy+[0,h],distance_upper_bound=.02)[1]for h in (-4.56,0,4.56)]
  m=np.max(ix,0)<len(a);v=a['co'][m]
  for tag in ['pa','heat','ratio','f770c']:
   for h,j in zip([-4.56,0,4.56],ix):
    b=a[tag][j[m]];blocks=a['block'][m];r=[]
    for k in set(blocks):
     ok=blocks==k
     if ok.sum()>=8:r.append(spearmanr(b[ok],v[ok]).statistic)
    rows.append(dict(field=t,tag=tag,dy=h,n=len(b),rho=spearmanr(b,v).statistic,blocks=len(r),median=np.median(r)))
  print(rows[-12:][0]['n'],t,[[r['tag'],round(r['rho'],3),round(r['median'],3)]for r in rows[-12:]])
  if t=='m':
   z=dict(np.load(R/'m31.npz'));b=match(z,1.5)
   v=[smooth(z['w'+k],np.sqrt(1.5**2-f*f)/(.08*2.35482))[65,410] for k,f in zip(['150','187','200'],[.08,.09,.09])]
   L=(v[1]-.25*v[0]-.75*v[2])/.9625
   print('marker',v,L,np.mean(a['pa']<L))
   dump('marker.json',dict(bands=v,proxy=L,fraction=np.mean(a['pa']<L),co=b['co'][65,410],mid=b['w2100'][65,410]))
 table('displaced.csv',rows)
def transient():
 rows=[]
 for band,d1 in [('087','06'),('158','07')]:
  A=sorted(R.glob('r0108414*'+band+'.npz'));B2=sorted(R.glob('r0108415*'+band+'.npz'))
  for strict in [True,False]:
   for noedge in [False,True]:
    a,b=[np.nanmedian([cal(p.stem,240,strict) for p in pp],0) for pp in [A,B2[int(noedge):]]]
    u,v=stars(a,.08),stars(b,.08);m=reg(u,v)
    delta=[ap(b-a,.30,i,j) for i,j in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]]
    rows.append(dict(band='F'+band,strict=int(strict),omit=int(noedge),delta=delta[0],lo=np.nanmin(delta),hi=np.nanmax(delta),**m))
    print('AT',band,strict,noedge,np.round(delta,1),m['n'],m['med'])
 table('sensitivity.csv',rows)
if __name__=='__main__':confirm();control();transient()
