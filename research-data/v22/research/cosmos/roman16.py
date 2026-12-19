from skynodes import *
from fetch16 import V,provenance
from getdisk16 import roman
ra0,dec0=83.7975,-5.4072222222
def sky(e,n):return ra0+e/3600/np.cos(np.deg2rad(dec0)),dec0+n/3600
def wfi(k):
 with asdf.open(V/k) as f:
  v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
  x,y=np.rint(w.invert(ra0,dec0,with_bounding_box=False)).astype(int)
  h,g=np.mgrid[-150:151,-150:151]*.05
  xx,yy=w.invert(*sky(-g,-h),with_bounding_box=False)
  s=np.s_[max(0,y-116):y+117,max(0,x-116):x+117]
  z=np.array(v['data'][s])*fac;q=np.array(v['dq'][s]);z[q&3>0]=np.nan
  key=k[-13:-9]+'_'+k.split('_')[1][-1]
  a=map_coordinates(z,[yy-max(0,y-116),xx-max(0,x-116)],order=1,cval=np.nan)
  return key,a,dict(**provenance(k),id=key,date=m['exposure']['start_time'].isot,px=x,py=y,valid=np.isfinite(a).mean())
def photo(a,name):
 lo,hi=np.nanpercentile(a,[.2,98])
 print(name,lo,hi,np.unravel_index(np.nanargmin(a),a.shape),np.unravel_index(np.nanargmax(a),a.shape))
 cv2.imwrite('/tmp/'+name+'.png',np.uint8(255*((a-lo)/(hi-lo)).clip(0,1)))
if __name__=='__main__':
 imgs={};rows=[]
 for k in roman():
  if not (V/k).is_file():continue
  key,a,r=wfi(k);imgs[key]=a;rows.append(r);photo(a,key)
 np.savez_compressed(V/'wfi.npz',**imgs);save('disk_roman',pd.DataFrame(rows))
