import numpy as np,cv2 as c,glob
for k in 'ABCD':
 o=[]
 for f in sorted(glob.glob('log/'+k+'_*.npz')):
  a=np.load(f)['data'][20:221,20:221] if k=='C' else np.load(f)['data'][60:261,60:261]
  a=a[::-1]
  v=np.nanmedian(a)
  b=np.arcsinh((a-v)/(np.nanpercentile(a,99.8)-v)*50)
  g=c.resize(np.clip(28+48*b,0,255).astype('uint8'),(250,250))
  c.putText(g,f[6:10],(5,17),0,.55,230)
  o.append(g)
 if o:c.imwrite(k+'.png',np.hstack(o))
