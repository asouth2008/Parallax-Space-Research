"""Roman F129 blind differential screen. Detections matched on the local tangent plane."""
from fields31 import *
from returns31 import ap
from scipy.ndimage import shift
def main():
 ims=[];rows=[];regs=[];S=[]
 for p in sorted(R.glob('r01098*.npz')):
  a=cal(p.stem,600,False);q=json.loads(str(np.load(p)['meta']))
  if not ims:cx=q['ra'];cy=q['dec']
  dy=(cy-q['dec'])*3600;dx=(cx-q['ra'])*3600*np.cos(np.deg2rad(cy))
  st=stars(a,.08);st[:,:2]+=[dy,dx];S.append(st)
  regis=reg(S[0],st);regs.append(regis)
  v=np.array([dy-regis['dy'],dx-regis['dx']])/.08
  ims.append(shift(a,v,order=1,cval=np.nan))
  print(p.name,regis,flush=True)
  rows.append(dict(id=p.stem,utc=q['start'],dy=v[0],dx=v[1]))
 ref=np.nanmedian(ims,axis=0);g=S[0];n=cKDTree(g[:,:2]).query(g[:,:2],k=2)[0][:,1]
 h=smooth(ref,.9)-smooth(ref,5);sy,sx=np.int32(np.round(g[:,:2].T/.08));v=h[sy,sx]
 ok=(v>12*mad(h))&(n>1.65)&(np.maximum(abs(sy-600),abs(sx-600))<552)
 xy=g[ok,:2]/.08-600;flux=np.array([[ap(a,.32,x,y)for a in ims]for y,x in xy]);m=np.isfinite(flux).all(1)&(flux.min(1)>0)
 flux=flux[m];xy=xy[m]
 rel=flux/np.median(flux,1)[:,None];zero=np.median(rel,axis=0);rel=rel/zero
 dif=rel[:,0]-np.median(rel[:,1:],axis=1);i=np.argmax(abs(dif))
 q=dict(ra=cx,dec=cy,n=len(rel),mad=mad(dif),zero=zero.tolist(),q=np.percentile(abs(dif),[50,90,100]).tolist(),bright=rows,reg=regs,worst=[*xy[i],*rel[i]])
 print(q)
 dump('south.json',q);table('south.csv',[dict(ra=cx-x*.08/3600/np.cos(np.deg2rad(cy)),dec=cy-y*.08/3600,**{'nJy'+str(i):v for i,v in enumerate(row)})for (y,x),row in zip(xy,flux)])
 save([ims[0][70:-70,70:-70],ims[1][70:-70,70:-70],ims[3][70:-70,70:-70]],'south',340,82)
if __name__=='__main__':main()
