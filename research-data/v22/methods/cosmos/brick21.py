from tracks19 import peaks as oldpeaks,align,transform
def peaks(z,cut):return oldpeaks(np.pad(z,((0,160),(0,160)),constant_values=np.nan),cut)
from skynodes import *
from scipy.stats import spearmanr
D=Path('vault21')
def stretch(z):
 lo,hi=np.nanpercentile(z,[4,99.92]);return np.uint8(255*np.arcsinh(np.nan_to_num((z-lo)/(hi-lo)).clip(0,1)*27)/np.arcsinh(27))
def img(z):
 a=stretch(z);b=np.stack([a*.93,a*.97,a],axis=2).astype('uint8');b[~np.isfinite(z)]=[70,26,76];return jpg(b)
def brick():
 meta=[];layers={}
 for f in sorted(D.glob('*.npy')):
  if not f.name.startswith(('brick','jw')):continue
  m=json.loads(f.with_suffix('.json').read_text());b='405' if '405n' in f.name else f.stem.split('f')[-1][:3]
  m['band']=b;meta.append(m);z=np.load(f)
  if len(z)==193:
   v=np.arange(241)*.8;z=map_coordinates(z,np.array(np.meshgrid(v,v))[::-1],order=1,cval=np.nan)
  layers[b]=z
 ref=peaks(layers['410'],1.5);ref=ref[(ref[:,:2].min(axis=1)>7)&(ref[:,:2].max(axis=1)<233)]
 t=pd.DataFrame(ref,columns=['x','y','peak']);t['id']=t.index+1;t['near']=cKDTree(ref[:,:2]).query(ref[:,:2],k=2)[0][:,1]
 t['ra']=266.535-(t.x-120)*.088/3600/np.cos(np.radians(-28.705));t['dec']=-28.705-(t.y-120)*.088/3600
 pix={};a={}
 for m in meta:
  b=m['band'];z=layers[b]
  p=peaks(z,1.5);M,n,scatter=align(ref,p,20)
  m.update(stars=n,scatter=scatter,**dict(zip('xx xy tx yx yy ty'.split(),M.ravel())))
  c=cv2.warpAffine(z,M,(241,241),borderValue=float('nan'));pix[b]=img(c);a[b]=c
  print(b,n,round(scatter,3),M[:,2])
  def phot(x,y):
   j,i=round(y),round(x);v=z[j-6:j+7,i-6:i+7]
   if v.shape!=(13,13):return [np.nan]*3
   u,w=np.mgrid[-6:7,-6:7];r=np.hypot(u+j-y,w+i-x);sky=v[(r>3.4)&(r<5.6)]
   if np.isfinite(sky).mean()<.75 or not np.isfinite(v[r<3.1]).all():return [np.nan]*3
   bg=np.nanmedian(sky);noise=max(.1,1.4826*np.nanmedian(abs(sky-bg)))
   f,g=[np.nansum((v-bg)*np.clip(rad+.5-r,0,1)) for rad in [1.9,2.55]]
   return [f,g,min(f/3.8,g/5.2)/noise]
  t[['f'+b,'w'+b,'s'+b]]=np.array([phot(x,y) for x,y in transform(ref,cv2.invertAffineTransform(M))])
 rgb=np.stack([stretch(a[k]) for k in ['212','410','466']],axis=2);pix['mix']=jpg(rgb)
 def color(u,v,k):
  for p in 'fw':t[k+p]=-2.5*np.log10(t[p+u]/t[p+v])
  t[k+'good']=(t[['s'+u,'s'+v]].min(axis=1,skipna=False)>8)&(abs(t[k+'f']-t[k+'w'])<.16)&(t.near>5)
 color('466','410','co');color('182','212','ir');color('158','213','wf')
 t['both']=t.cogood&t.irgood;t['triple']=t.both&t.wfgood
 summaries=[]
 for k,q in [('Webb',t[t.both]),('Roman',t[t.cogood&t.wfgood]),('joint',t[t.triple]),('joint_wide',t[t.triple])]:
  f='w' if k.endswith('wide') else 'f';x=q[('ir' if k=='Webb' else 'wf')+f];y=q['co'+f];z=q['ir'+f]
  summaries.append([k,len(q),spearmanr(x,y).statistic,spearmanr(x,z).statistic,y[x<x.median()].median(),y[x>=x.median()].median()])
 a=pd.DataFrame(summaries,columns='sample n rho crossrho bluer redder'.split());print(a);print(t[t.triple].nlargest(6,'cof')[['id','x','y','cof','irf','wff']])
 save('brick_stars',t);save('brick_frames',pd.DataFrame(meta));save('brick_tests',a)
 pack('brick21',dict(pix=pix,stars=compact(t[t.cogood][['id','x','y','ra','dec','cof','cow','irf','wff','triple','wfgood','irgood']],7),stats=compact(a,5),n=len(t)))
if __name__=='__main__':brick()
