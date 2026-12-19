from super14 import *
from skynodes import *
from scipy.ndimage import maximum_filter
def digest(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def run():
 records=[];images={};controls=[]
 for k,(n,url) in enumerate(selected()):
  with asdf.open(P/n) as f:
   v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
   a,b=map(float,w.invert(sn.ra.deg,sn.dec.deg,with_bounding_box=False))
   x,y=round(a),round(b);s=np.s_[y-40:y+41,x-40:x+41]
   z=np.array(v['data'][s])*fac;dq=np.array(v['dq'][s])
   images['z'+str(k)]=z;images['q'+str(k)]=dq
   gy,gx=np.mgrid[-60:61,-60:61]*.06
   xx,yy=w.invert(sn.ra.deg-gx/3600/np.cos(sn.dec.radian),sn.dec.deg-gy/3600,with_bounding_box=False)
   r=map_coordinates(z,[yy-y+40,xx-x+40],order=1,cval=np.nan)
   bad=map_coordinates((dq&3>0).astype('u1'),[yy-y+40,xx-x+40],order=0,cval=1)
   r[bad>0]=np.nan;np.save(P/f'thumb{k}.npy',r)
   band=n.split('_')[-2].upper()
   sx=max(x-1250,0);sy=max(y-1250,0)
   sl=np.s_[sy:y+1250,sx:x+1250]
   q=v['dq'][sl];zz=v['data'][sl]*fac
   clean=np.where((q==0)&np.isfinite(zz),zz,0)
   j,i=np.where((maximum_filter(clean,size=15)==clean)&(clean>np.nanmedian(zz)+1))
   sel=(j>=22)&(i>=22)&(j<q.shape[0]-22)&(i<q.shape[1]-22)&(np.hypot(i+sx-x,j+sy-y)>70)
   j,i=j[sel],i[sel];ind=np.argsort(clean[j,i])[-450:];j,i=j[ind],i[ind]
   Y,X=np.mgrid[-20:21,-20:21];dist=np.hypot(Y,X)
   Z=zz[j[:,None,None]+Y,i[:,None,None]+X];Q=q[j[:,None,None]+Y,i[:,None,None]+X]
   keep=((Q[:,:, :]&3)[:,dist<6].max(axis=1)==0)
   bg=np.nanmedian(Z[:,(dist>=13)&(dist<20)],axis=1);F=(Z[:,dist<6]-bg[:,None]).sum(axis=1)
   keep&=(F>30)&(F/(clean[j,i]-bg)<20)&(F/(clean[j,i]-bg)>2)
   ra,de=w(i[keep]+sx,j[keep]+sy,with_bounding_box=False)
   for a1,b1,f1 in zip(ra,de,F[keep]):controls.append([k,a1,b1,f1])
   print(k,n,len(ra),flush=True)
   records.append(dict(frame=k,band=band,visit=k%2+1,exposure=int(n.split('_')[1]),utc=m['exposure']['start_time'].isot,x=a,y=b,fac=fac,sha256=digest(P/n),url=url))
 np.savez_compressed(P/'native.npz',**images)
 save('sn_inputs',pd.DataFrame(records));save('sn_refs',pd.DataFrame(controls,columns=['frame','ra','dec','sum_mjysr']).round(9))
if __name__=='__main__':run()
