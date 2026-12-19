from cut18 import *
def arrays():
 if not (V/'webb.npz').exists():np.savez_compressed(V/'webb.npz',**{k:np.load(V/(k+'.npy')) for k in names()})
 return {**{k.split('-o')[1][:3]+'_'+k[-5:]:v for k,v in np.load(V/'webb.npz').items()},**np.load(V/'roman.npz')}
def stretch(x,hi=99.5):
 a,b=np.nanpercentile(x,[1,hi])
 return np.uint8(np.nan_to_num(np.arcsinh(8*((x-a)/(b-a)).clip(0,1))/np.arcsinh(8))*255)
if __name__=='__main__':
 a=arrays()
 for k,v in a.items():
  y,x=np.unravel_index(np.nanargmax(v),v.shape);print(k,x,y,np.nanmax(v))
  cv2.imwrite('/tmp/18'+k+'.png',stretch(v,98))
