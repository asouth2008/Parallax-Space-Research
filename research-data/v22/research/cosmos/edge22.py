from brick21 import peaks,img
from tracks19 import align,transform
from skynodes import *
from scipy.ndimage import binary_erosion
from astropy.table import Table
import io
D=Path('vault22')
def extract():
 d=pd.read_csv(R/'cloud_stars.csv');s=d[d['repeat']];native={};sample=[]
 for f in sorted(D.glob('jw106*.npy')):
  k=f.stem;z=np.load(f);j=json.load(open(f.with_suffix('.json')));band=int(k.split('f')[-1][:3]);pix=j['step']
  ref=(d[['x','y']].values-d.loc[d.id==452,['x','y']].values)*.11/.047+140
  sub=np.max(abs(ref-140),axis=1)<147;A=ref[sub];Q=peaks(z,2)
  M,n,sc=align(A,Q,14);print(band,M,n,sc)
  pos=transform(ref,cv2.invertAffineTransform(M));xy=pos[d['repeat'].values];a,b=xy[s.id.values==452][0];print('center',a,b,z[round(b),round(a)])
  with fits.open(io.BytesIO((D/(k+'_0_115200.bin')).read_bytes())) as h:
   w=WCS(h[1].header).celestial;off=h[1].fileinfo()['datLoc'];W=h[1].header['NAXIS1']
  x,y=w.all_world2pix(266.83579749-(xy[:,0]-140)*.047/3600/np.cos(np.radians(-28.376672)),-28.376672-(xy[:,1]-140)*.047/3600,0)
  raw=(D/(k+'_'+str(j['start'])+'_'+str(j['length'])+'.bin')).read_bytes();assert hashlib.sha256(raw).hexdigest()==j['digest']
  v=np.frombuffer(raw,dtype='>f4').reshape(-1,W);y-=(j['start']-off)//(4*W)
  N=int(np.ceil(.53/pix));A=[]
  for i,x0,y0 in zip(s.id,x,y):
   u1,v1=round(x0),round(y0)
   if min(u1,v1,W-1-u1,len(v)-1-v1)<N:continue
   stamp=v[v1-N:v1+N+1,u1-N:u1+N+1].astype('f4')
   if not np.isfinite(stamp).all():continue
   sample.append([band,i,pix,x0-u1,y0-v1,n,sc,a,b])
   A.append(stamp)
  native[str(band)]=np.stack(A)
 np.savez_compressed(D/'edge.npz',**native)
 pd.DataFrame(sample,columns='band id step dx dy matches medpx x452 y452'.split()).to_csv(D/'sample.csv',index=False)
def edge():
 t=pd.read_csv(D/'sample.csv');z=np.load(D/'edge.npz');cat=pd.read_csv(R/'cloud_native.csv');out=[];images={}
 for b,u1 in t.groupby('band'):
  k='b'+str(b);p=z[str(b)];N=len(p[0])//2;v,u=np.mgrid[-N:N+1,-N:N+1]
  d=np.hypot(u[None]-u1.dx.values[:,None,None],v[None]-u1.dy.values[:,None,None])*u1.step.iloc[0]
  bg=np.nanmedian(np.where((d>.31)&(d<.49),p,np.nan),axis=(1,2))
  i=np.where(u1.id.values==452)[0][0];images[k]=img(p[i]);images[k+'ref']=img(np.load('vault21/'+k+'.npy'))
  for r in [.14,.19]:
   flux=np.sum((p-bg[:,None,None])*np.clip((r-d)/u1.step.iloc[0]+.5,0,1),axis=(1,2))
   for tag in [k,k+'a',k+'b']:
    v0=cat[(cat.layer==tag)&(cat.arcsec==r)].set_index('id').reindex(u1.id)
    dm=-2.5*np.log10(flux/v0.flux.values);dm[i]=np.nan;med=np.nanmedian(dm)
    w=-2.5*np.log10(flux[i]/v0.flux.iloc[i])-med
    out.append([b,tag,r,flux[i],np.isfinite(dm).sum(),w,100*(10**(-.4*w)-1),1.4826*np.nanmedian(abs(dm-med))])
 a=pd.DataFrame(out,columns='band ref aperture signal controls delta_mag change scatter'.split());print(a.to_string(index=False));save('edge_tests',a);pack('edge22',dict(images=images,rows=compact(a),meta=compact(t[t.id==452])))
if __name__=='__main__':extract();edge()
