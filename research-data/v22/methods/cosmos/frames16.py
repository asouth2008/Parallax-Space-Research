from skynodes import *
from fetch16 import V,provenance,products
def extract():
 pts=pd.read_csv(R/'optical_stars.csv');frames=[];out={}
 for k,v in sorted(products().items()):
  with fits.open(V/k) as h:
   u=h[0].header;name=v.split('_')[5];w=WCS(h['SCI',1].header,h)
   x,y=w.all_world2pix(pts.ra.values,pts.dec.values,0)
   # Jacobian in arcsec per pixel around each star
   def plane(a,b):
    ra,de=w.all_pix2world(x+a,y+b,0)
    return np.c_[ra*np.cos(np.deg2rad(pts.dec)),de]*3600
   J=np.stack([(plane(1,0)-plane(-1,0))/2,(plane(0,1)-plane(0,-1))/2],axis=2)
   a=h['SCI',1].data;flag=h['DQ',1].data;hh=h['SCI',1].header
   i,j=np.mgrid[-13:14,-13:14]
   xx=np.rint(x).astype(int)[:,None,None]+j;yy=np.rint(y).astype(int)[:,None,None]+i
   ok=(xx>=0)&(yy>=0)&(xx<a.shape[1])&(yy<a.shape[0])
   b=a[yy.clip(0,2047),xx.clip(0,4095)]/u['EXPTIME']*hh['PHOTFLAM']*hh['PHOTPLAM']**2/2.99792458e18*1e29
   q=flag[yy.clip(0,2047),xx.clip(0,4095)]
   # Fit local translation from moderate brightness stars away from the top ten
   ix=x-np.rint(x);iy=y-np.rint(y)
   for _ in range(4):
    d=(j-ix[:,None,None])**2+(i-iy[:,None,None])**2
    wt=np.where(d<16,(b-np.median(b,axis=(1,2))[:,None,None]).clip(0)*np.exp(-d/6),0)
    dx,dy=[(wt*s).sum((1,2))/wt.sum((1,2)) for s in [j,i]]
    ref=ok.all((1,2))&(np.arange(len(x))>=10)&(np.hypot(dx-ix,dy-iy)<2)
    ix=x-np.rint(x)+np.nanmedian((dx+np.rint(x)-x)[ref]);iy=y-np.rint(y)+np.nanmedian((dy+np.rint(y)-y)[ref])
   n=k[:9];out[n]=b.astype('f4');out[n+'q']=np.where(ok,q,32767).astype('i2')
   out[n+'J']=J;out[n+'c']=np.c_[ix,iy,x,y]
   frames.append(dict(**provenance(k),id=n,visit=int(k[4:6]),band=name,mjd=u['EXPSTART'],utc=Time(u['EXPSTART'],format='mjd').isot,seconds=u['EXPTIME'],good=ref.sum(),dx=ix[0]+round(x[0])-x[0],dy=iy[0]+round(y[0])-y[0],xy_residual_px=np.median(np.hypot(dx-ix,dy-iy)[ref])))
   print(n,frames[-1],np.unique(q[0,9:18,9:18]),flush=True)
 save('single_frames',pd.DataFrame(frames))
 np.savez_compressed(V/'frames.npz',**out)
if __name__=='__main__':extract()
