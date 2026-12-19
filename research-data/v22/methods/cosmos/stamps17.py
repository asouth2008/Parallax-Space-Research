from zoom17 import *
from skynodes import *
def stamp():
 d=pd.read_csv(R/'cluster_roman.csv');a={};rows=[]
 for k,url in fieldfiles().items():
  r=d[d.file==k.replace('coadd.asdf','cat.parquet')].iloc[0]
  with asdf.open(V/k) as f:
   v=f['roman'];w=v['meta']['wcs']
   y,x=np.mgrid[-130:131,-130:131]*.05
   xx,yy=w.invert(r.ra-x/3600/np.cos(np.radians(r.dec)),r.dec-y/3600,with_bounding_box=False)
   i=int(xx.min())-3;j=int(yy.min())-3;z=np.array(v['data'][j:int(yy.max())+4,i:int(xx.max())+4])
   img=map_coordinates(z,[yy-j,xx-i],order=1,cval=np.nan)
   a[r.band]=img.astype('f4');rows.append(dict(host=r.host,date=r.date,band=r.band,ra=r.ra,dec=r.dec,url=url,sha256=hashlib.file_digest((V/k).open('rb'),'sha256').hexdigest()))
   print(k,np.nanpercentile(img,[0,40,99,100]))
 np.savez_compressed(V/'close.npz',**a);save('cluster_stamps',pd.DataFrame(rows))
def render():
 b={}
 for k,z in np.load(V/'close.npz').items():
  x=z-np.nanmedian(z);s=np.nanmedian(abs(x));y=np.arcsinh(x/s)
  im=np.uint8(np.nan_to_num(np.clip((y+1.5)/(np.nanmax(y)+1.5),0,1))*255)
  cv2.imwrite('/tmp/'+k+'pair.png',im);b[k]=jpg(im)
 return b
if __name__=='__main__':stamp();render()
