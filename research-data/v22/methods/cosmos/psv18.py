from skynodes import *
from galaxy18 import V,pts
def ps(n):
 p=pd.read_csv('records/planets.csv').query(f'hostname=="Kepler-{n}"').iloc[0]
 a=[]
 for i in 'grizy':
  with fits.open(V/f'ps{n}{i}.fits') as h:
   v=h[0];x,y=WCS(v.header).celestial.all_world2pix(p.ra,p.dec,0);im=v.data
   if i=='i':print(n,im.shape,x,y,[(k,v.header[k]) for k in v.header if k.startswith(('MJD','DATE','FPA','EXPTIME','BOFF','BSOFT','BLANK','BUNIT'))][:10])
   b=im[80:161,80:161];s=b-np.nanmedian(b);z=np.arcsinh(s/np.nanmedian(abs(s)));a.append(cv2.resize(np.uint8(255*np.nan_to_num((z+2)/(np.nanmax(z)+2)).clip(0,1)),(200,200)))
 cv2.imwrite('/tmp/ps'+str(n)+'.png',np.vstack([np.hstack(a[:3]),np.hstack([a[3],a[4],a[0]])]))
if __name__=='__main__':ps(66);ps(67)
