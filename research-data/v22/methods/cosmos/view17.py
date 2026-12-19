from skynodes import *
from pathlib import Path
V=Path('vault17')
def picture(z):
 a,b=np.nanpercentile(z,[2,98]);return np.uint8(255*np.nan_to_num((z-a)/(b-a)).clip(0,1))
if __name__=='__main__':
 for k in sorted(V.glob('*.npy')):
  a=np.load(k);b=picture(a)
  print(k.name,np.nanpercentile(a,[5,50,95]).round(1))
  cv2.imwrite('/tmp/'+k.stem+'17.png',b)
