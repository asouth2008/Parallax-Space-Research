from binary15 import *
def read(n):return pd.read_csv(R/(n+'.csv'))
def show(a,l,h,scale=20,gray=False):
 z=np.uint8(255*np.arcsinh(scale*np.nan_to_num((a-l)/(h-l)).clip(0,1))/np.arcsinh(scale))
 return jpg(z if gray else cv2.applyColorMap(z,cv2.COLORMAP_INFERNO))
def make():
 _,ims=reduce()
 cubes=np.load(V/'ifu.npz');stamps=np.load(V/'roman.npz')
 def cut(a,k,dx=0,dy=0):
  y,x=np.mgrid[-60:61,-60:61]*k/60
  return map_coordinates(a,[len(a)//2+y-dy,len(a)//2+x-dx],order=1,cval=np.nan)
 def hst(e,n,peak):
  return [show(cut(ims[h+s],20,e*20,n*20),0,peak,32,True) for h in ['hst','red'] for s in ['04','38','39']]
 rom=[np.nanmedian([stamps[k] for k in stamps if b in k],axis=0) for b in ['f062','f158','f184']]
 snapshots=hst(.16,-.08,610)+[show(cut(z,16.667,.16/.06,-.08/.06),0,h,30) for z,h in zip(rom,[4,25,27])]+[show(cut(ims[k],20,3.2,-1.6),0,h,32) for k,h in [('o001_f277w',1900),('o015_f360m',3900)]]
 for j in range(4):
  a=cubes[str(j)];snapshots.append(show(cut(a,1/.03),np.nanpercentile(a,28),np.nanpercentile(a,99.94),15))
 q=['optical_test','ifu_bins','ulx_flux','ulx_compare','optical_stars','n300_images','n300_offsets']
 u={k:compact(read(k),7) for k in q};u['images']=snapshots
 stars=read('optical_stars');u['clips']=[hst(r.e,r.n,190) for r in stars.iloc[:10].itertuples()]
 u['field']=show(ims['hst38'],1,120,16,True)
 u['repeats']=[show(cut(stamps[k],16.667,.16/.06,-.08/.06),0,27,30) for k in sorted(stamps) if 'f062' not in k]
 pack('ulx15',u)
if __name__=='__main__':make()
