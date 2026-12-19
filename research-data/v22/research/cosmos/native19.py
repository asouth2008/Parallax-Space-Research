from center19 import *
def cut():
 t=pd.read_csv(R/'cloud_frames.csv');d=pd.read_csv(R/'cloud_stars.csv');s=d[d['repeat']].copy()
 xys=s[['x','y']].values;nn=cKDTree(xys).query(xys,k=41)[1][:,1:]
 out=[];base={};small={};ims=[]
 for r in t[t.layer.isin(['b212','b212a','b212b','b480','b480a','b480b'])].itertuples():
  k=r.product
  m=json.load(open(V/(k+'.json')));w,off,W,H,_=ch.info(k)
  raw=ch.chunk(k,m['start'],m['length']);assert hashlib.sha256(raw).hexdigest()==m['digest']
  z=np.frombuffer(raw,dtype='>f4').reshape(-1,W);lo=(m['start']-off)//(4*W)
  xy=cv2.transform(xys[None],cv2.invertAffineTransform(np.array([[r.xx,r.xy,r.tx],[r.yx,r.yy,r.ty]])))[0]
  xx,yy=w.all_world2pix(*world(*((xy-200)*.11).T,'sgrb'),0);step=m['step'];N=int(np.ceil(.53/step))
  L=[]
  for id,x,y in zip(s.id,xx,yy-lo):
   i,j=round(x),round(y);a=z[j-N:j+N+1,i-N:i+N+1];u,v=np.mgrid[-N:N+1,-N:N+1]
   dist=np.hypot(u+j-y,v+i-x)*step
   if id in [174,309,688]:
    small[r.layer+'_'+str(id)]=a.astype('f4')
    ims.append([r.layer,id,x,y+lo,step,N])
   sky=a[(dist>.31)&(dist<.49)];bg=np.nanmedian(sky)
   L.append([np.sum((a-bg)*np.clip((rad-dist)/step+.5,0,1)) if np.isfinite(a).all() else np.nan for rad in [.14,.19]])
  L=np.array(L)
  if r.layer in ('b212','b480'):base[r.layer]=L
  for h,radius in enumerate([.14,.19]):
   if r.layer in ('b212','b480'):dm=np.zeros(len(s))
   else:
    q=-2.5*np.log10(L[:,h]/base[r.layer[:4]][:,h]);dm=q-np.nanmedian(q[nn],axis=1)
   out.extend([[id,r.layer,radius,u,y] for id,u,y in zip(s.id,L[:,h],dm)])
 o=pd.DataFrame(out,columns='id layer arcsec flux delta_mag'.split())
 save('cloud_native',o);save('native_positions',pd.DataFrame(ims,columns='layer id x y step halfsize'.split()))
 np.savez_compressed(V/'native.npz',**small)
if __name__=='__main__':cut()
