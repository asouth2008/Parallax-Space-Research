import numpy as np,glob,cv2 as c
out=[]
for i in [11089,9260,3522,3570,10047,131,3]:
 ims=[]
 for f in sorted(glob.glob('cut/g*.npz')):
  t=np.load(f);g=t['data'][list(t['ids']).index(i)][::-1]
  ims.append(g)
 A=np.array(ims)
 u=np.nanpercentile(A[:,40:55,40:55],99)
 v=np.nanmedian(A)
 row=np.hstack(ims)
 out.append(np.clip(np.arcsinh((row-v)/(u-v)*20)*62+20,0,255).astype('uint8'))
c.imwrite('eye.png',np.vstack(out))
