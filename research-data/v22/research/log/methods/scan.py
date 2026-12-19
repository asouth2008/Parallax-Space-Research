import cv2 as c,numpy as np
c.setNumThreads(3)
a=c.imread('ab.jpg')
print(a.shape,flush=True)
np.save('a',a)
out=[]
t=np.arange(96)*np.pi/48
r=np.arange(1,53)
X,Y=[np.float32(54+f(t)[:,None]*r) for f in (np.cos,np.sin)]
for i in range(0,21000,1500):
 b=c.cvtColor(a[i:i+1500],c.COLOR_BGR2GRAY)
 d=c.GaussianBlur(b,(13,13),3)
 y,x=np.where((d>78)&(d==c.dilate(d,np.ones((19,19),np.uint8))))
 for xx,yy in zip(x,y+i):
  h=a[yy-54:yy+55,xx-54:xx+55]
  if h.shape!=(109,109,3):continue
  col=h[52:57,52:57].mean((0,1))
  if col[2]-col[0]<-15 or col.min()<42:continue
  p=c.remap(h,X,Y,c.INTER_LINEAR).astype('f')
  g=p.mean(2)
  if np.median(g[:,5])<48 or np.median(g[:,10])<22:continue
  s=np.minimum(g[:,5:-5]-g[:,:-10],g[:,5:-5]-g[:,10:])
  w=np.clip((s-3)/20,0,1)
  w=c.GaussianBlur(w,(7,3),1.5)
  score=w.mean(0)
  out.append((score.max(),xx,yy,score.argmax()+6))
 print(i,len(out),flush=True)
np.save('out',sorted(out,reverse=True))
