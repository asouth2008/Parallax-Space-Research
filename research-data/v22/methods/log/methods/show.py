import numpy as np,cv2 as c,sys
a=np.load('a.npy',mmap_mode='r')
def show(o,name='mont.jpg',n=8,m=6,w=144):
 im=np.zeros((m*w,n*w,3),np.uint8)
 for i,(_,x,y,r) in enumerate(o[:m*n]):
  x,y=int(x),int(y);d=int(max(34,r*1.9))
  crop=a[y-d:y+d,x-d:x+d]
  if not crop.size:continue
  v=c.resize(crop,(w,w))
  c.putText(v,str(i),(1,14),0,.43,(40,240,240),1)
  im[i//n*w:i//n*w+w,i%n*w:i%n*w+w]=v
 c.imwrite(name,im)
if __name__=='__main__':show(np.load('out.npy'))
