from retrieve13 import *
from sources13 import V
from scipy.ndimage import label
def build():
 neg=np.unpackbits(np.load('vault12/native.npz')['negative'],axis=-1)
 pix=[];info=[];images=[];raw={};co={}
 for i,j,n,url in members():
  if i not in co:
   with asdf.open(P/manifest.name[i].replace('cat.parquet','coadd.asdf')) as f:
    v=f['roman'];w=v['meta']['wcs']
    mask=(neg[i-410]&neg[(i-410)^1])[500:4500,500:4500]
    Y,X=np.where(mask);Y+=500;X+=500
    ids=label(mask,structure=np.ones((3,3)))[0][Y-500,X-500]
    A,D=w(X,Y);ctx=v['context'][0][Y,X]
    co[i]=(A,D,ctx,X,Y,ids)
  A,D,ctx,X,Y,ids=co[i]
  with asdf.open(P/n) as f:
   v=f['roman'];m=v['meta'];w=m['wcs']
   x0,y0=w.invert(150.1020512573491,2.187317139400282,with_bounding_box=False)
   a,b=int(round(float(x0))),int(round(float(y0)))
   cut=np.s_[b-10:b+11,a-10:a+11]
   x,y=w.invert(A,D,with_bounding_box=False);u=np.rint(x).astype(int);t=np.rint(y).astype(int)
   u=np.clip(u,10,4077);t=np.clip(t,2,4085)
   dq=np.asarray(v['dq']);data=np.asarray(v['data'])
   ok=((ctx & (1<<j))>0)&(x>10)&(x<4077)&(y>2)&(y<4085)
   # Uniform nearest pixel and radius screen. Keep unassociated rows in the denominator.
   z=pd.DataFrame(dict(frame=i,j=j,X=X,Y=Y,component=ids,covered=ok,nearest_hot=ok&((dq[t,u]&2048)>0)))
   for offset in [0,-8,8]:
    hot=np.zeros(len(X),bool);bad=hot.copy()
    for s in [-1,0,1]:
     for r in [-1,0,1]:
      valid=ok&((x-u-s)**2+(y-t-r)**2<=.85**2)
      h=(dq[t+r,u+s+offset]&2048)>0
      hot|=valid&h;bad|=valid&h&(data[t+r,u+s+offset]<0)
    z['hot_'+str(offset)]=hot;z['negative_'+str(offset)]=bad
   pix.append(z)
   u0,t0=w.invert(q.w_ra[128],q.w_dec[128],with_bounding_box=False)
   # science arrays in native DN/s, conversion factor to MJy/sr
   fac=float(m['photometry']['conversion_megajanskys'])
   meta=dict(frame=i,j=j,detector=n.split('_')[2],start=str(m['exposure']['start_time'].isot),x=a,y=b,x0=float(x0),y0=float(y0),gx=float(u0),gy=float(t0),signal=data[b,a],err=v['err'][b,a],dq=int(dq[b,a]),adjacent_warm=int(np.sum((dq[b-1:b+2,a-1:a+2]&4096)>0)),dumo=v['dumo'][b,a],conversion=fac,product=n,url=url,sha256=hashlib.file_digest((P/n).open('rb'),'sha256').hexdigest())
   for k in ['data','err','dq','dumo']:raw[str(i)+'_'+str(j)+'_'+k]=np.asarray(v[k][cut]).copy()
   # Compare the two uncombined exposures on the same uniform grid, before and after masking HOT.
   a1=q.w_ra[128]+(40-np.arange(81))*.05/3600/np.cos(q.w_dec[128]*np.pi/180)
   b1=q.w_dec[128]+(np.arange(81)-40)*.05/3600
   xx,yy=w.invert(*np.meshgrid(a1,b1),with_bounding_box=False)
   raw[str(i)+'_'+str(j)+'_xy']=np.array([xx,yy])
   A1=sample(data,xx,yy)*fac
   keep=sample(((dq&2049)>0).astype(np.float32),xx,yy)==0
   raw[str(i)+'_'+str(j)+'_sample']=A1;raw[str(i)+'_'+str(j)+'_keep']=keep
   for rad in [.25,.4]:
    r0=rr<=rad;bg=A1[r0].mean()-analyze(A1[None],rad)['center_minus_ring'][0]
    key=str(int(rad*100))
    meta['signal'+key]=A1[r0].mean()-bg
    meta['clean'+key]=np.mean(A1[r0&keep])-bg
    meta['n'+key]=int((keep&r0).sum())
   print(i,j,a,b,meta['signal'],meta['dq'],meta['signal25'],meta['clean25'],flush=True)
   info.append(meta)
   images.append(dict(z=np.rint(np.nan_to_num(data[cut])*1000).astype(int).tolist(),q=dq[cut].astype(int).tolist()))
 t=pd.concat(pix)
 save('detector_products',pd.DataFrame(info));save('detector_matches',t)
 v=t.groupby(['frame','X','Y','component']).max(numeric_only=True).reset_index()
 print(v.groupby('frame').sum().iloc[:,4:].to_string())
 s=v.groupby(['frame','component']).max().reset_index()
 print(s.groupby('frame').sum().iloc[:,3:].to_string())
 np.savez(V/'detector.npz',**raw)
 pack('sensors13',dict(images=images,meta=compact(pd.DataFrame(info),7),stats=compact(v.groupby('frame').sum().reset_index()),groups=compact(s.groupby('frame').sum().reset_index())))
if __name__=='__main__':build()
