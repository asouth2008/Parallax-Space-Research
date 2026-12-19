from silhouette16 import *
def radial():
 a,reg,v=align()
 s,q=coords()
 tests=[];bands=['f277w','f300m','f335m']
 for width in [.09,.19]:
  for off in np.arange(.55,1.251,.05):
   for side in [-1,1]:
    lane=np.abs(s*side-off)<.076
    vals=[]
    for k in bands:
     z=a[k];bg=np.mean([np.nanmedian(z[lane&(q*h>.60)&(q*h<.83)]) for h in [-1,1]])
     vals.append(np.nanmedian(z[lane&(abs(q)<width)])/bg)
    x,y,z=vals;interp=x+(z-x)*.23/.58
    tests.append([width,round(off,2),side,*vals,interp,1-y/interp if interp>0 else np.nan])
 rows=[]
 for k,t in v.items():
  for i,z in enumerate(t):
   y,x=np.mgrid[:301,:301]
   m=(np.abs(s)<.46)&(abs(q)<.48)
   for sign in [-1,1]:
    val=np.where(m&(q*sign>.04),z,np.nan)
    if not np.isfinite(val).any():continue
    u,w=np.unravel_index(np.nanargmax(val),val.shape)
    rows.append([k,i+1,sign,w,u,z[u,w],np.isfinite(z[m]).mean()])
 return dict(disk_radial=pd.DataFrame(tests,columns='width radius side f277w f300m f335m interp dip'.split()),disk_peaks=pd.DataFrame(rows,columns='band exposure side x y peak valid'.split()))
if __name__=='__main__':
 for k,a in radial().items():save(k,a)
