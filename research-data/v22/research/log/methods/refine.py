from show import *
from scipy.spatial import cKDTree
o=np.load('out.npy')
o=o[np.sort(np.unique(o[:,1:3].astype(int)//5,axis=0,return_index=True)[1])]
print(len(o))
t=np.arange(72)*np.pi/36
r=np.arange(1,48)
X,Y=[np.float32(54+f(t)[:,None]*r) for f in (np.cos,np.sin)]
res=[]
for _,x,y,_ in o:
 x,y=int(x),int(y)
 h=a[y-54:y+55,x-54:x+55]
 if h.mean(2).max()>241 or h[54,54,2]<h[54,54,0]:continue
 p=c.remap(h,X,Y,c.INTER_LINEAR).astype('f')
 g=p.mean(2)
 if np.median(g[:,6])<50 or np.percentile(g[:,7],20)<32 or np.max(g[:,14:])>g[:,:3].mean()*1.25:continue
 for k,v in enumerate([p[:,:,0]-.7*p[:,:,2],p[:,:,2]-.68*p[:,:,0],g]):
  u=c.GaussianBlur(v,(5,3),1)
  s=np.minimum(u[:,5:-5]-u[:,:-10],u[:,5:-5]-u[:,10:])
  w=c.GaussianBlur(np.clip((s-2)/13,0,1),(7,5),1.45)
  z=(w**1.5).mean(0)
  res.append((z.max(),x,y,z.argmax()+6,k))
res=np.array(sorted(res,reverse=True))
np.save('res',res)
for k in range(3):show(res[res[:,4]==k,:4],f'm{k}.jpg',8,5,126)
