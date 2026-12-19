from extract17 import *
from scipy.ndimage import gaussian_filter1d
from view17 import picture
def images():
 if (V/'webb.npz').exists():return list(np.load(V/'webb.npz').values())
 d={k:np.load(V/(k+'.npy')) for k in filters};np.savez_compressed(V/'webb.npz',**d);return list(d.values())
def layers(a,c=1):
 p,m,t,h,b,r,v,f,w=a
 return [p-c*m,f-c*w,b-c*r,h-c*t,v-c*w]
def traces(a,pa=155.79):
 A=np.deg2rad(pa);q=np.arange(-24,20.01,.2);d=np.arange(-15,16,2.5);w=d[:,None,None]+np.linspace(-1.2,1.2,13)[None,:,None]
 x=150+(-np.sin(A)*q-np.cos(A)*w)*5;y=150+(-np.cos(A)*q+np.sin(A)*w)*5
 t=np.nanmedian([map_coordinates(r,[y,x],order=1,cval=np.nan) for r in a],axis=2)
 for v in t:
  for r in v:
   k=np.isfinite(r);r[~k]=np.interp(q[~k],q[k],r[k]) if k.any() else np.nan
 return d,q,gaussian_filter1d(t,2,axis=-1)
if __name__=='__main__':
 a=layers(images());rom=np.load(V/'wfi.npz')
 for i,r in enumerate(a):cv2.imwrite('/tmp/l'+str(i)+'.png',picture(r))
 d,q,t=traces(a+[rom['f158_2'],rom['f213_3']])
 for i,z in enumerate(d):print(z,q[np.nanargmax(t[:,i],axis=-1)].round(1),np.nanmax(t[:5,i],axis=-1).round(1))
