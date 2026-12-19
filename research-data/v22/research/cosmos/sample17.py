from extract17 import *
from wfi17 import files
from view17 import picture
def digest(k):return hashlib.file_digest((V/k).open('rb'),'sha256').hexdigest()
def run():
 imgs={};rows=[]
 for k,url0 in files().items():
  with asdf.open(V/k) as f:
   v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
   y,x=np.mgrid[-150:151,-150:151]*.20
   xx,yy=w.invert(*world(x,y,(ra,dec)),with_bounding_box=False)
   x0,y0=max(0,int(xx.min())-2),max(0,int(yy.min())-2)
   s=np.s_[y0:int(yy.max())+4,x0:int(xx.max())+4]
   z=np.array(v['data'][s])*fac;q=np.array(v['dq'][s]);z[q&3>0]=np.nan
   key=k[-13:-9]+'_'+k.split('_')[1][-1]
   a=map_coordinates(z,[yy-y0,xx-x0],order=1,cval=np.nan).astype('f4')
   imgs[key]=a;rows.append(dict(key=key,url=url0,date=m['exposure']['start_time'].isot,coverage=np.isfinite(a).mean(),digest=digest(k),factor=fac))
   print(key,np.isfinite(a).mean(),np.nanpercentile(a,[5,50,95]),flush=True)
   cv2.imwrite('/tmp/'+key+'17.png',picture(a))
 np.savez_compressed(V/'wfi.npz',**imgs);(V/'wfi.json').write_text(json.dumps(rows))
if __name__=='__main__':run()
