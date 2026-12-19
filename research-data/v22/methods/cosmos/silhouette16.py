from skynodes import *
from fetch16 import V
from scipy.ndimage import gaussian_filter
# Output 0.05" per pixel. North up. Axis runs from upper left to lower right.
def smooth(z,sig):
 w=gaussian_filter(np.isfinite(z).astype(float),sig)
 return np.where(w>.8,gaussian_filter(np.nan_to_num(z),sig)/w,np.nan)
def center(z,x,y):
 Y,X=np.indices(z.shape);a=np.hypot(X-x,Y-y)
 peak=np.nanargmax(np.where(a<6,z,np.nan));y,x=np.unravel_index(peak,z.shape)
 for i in range(4):
  l=np.hypot(X-x,Y-y)
  w=np.where(l<4.5,(z-np.nanmedian(z[(l>5)&(l<7)])).clip(0),0)
  x=np.nansum(w*X)/np.nansum(w);y=np.nansum(w*Y)/np.nansum(w)
 return x,y
def align():
 w=np.load(V/'webb.npz');r=np.load(V/'wfi.npz');images={};rows=[]
 X0,Y0=center(w['f300m'],136,95)
 for im in [r,w]:
  for k in sorted(im):
   z=im[k];b=k.split('_')[0];a=0;d=0
   if b=='f146':rows.append([k,b,'center masked',np.nan,np.nan]);continue
   if b!='f062':
    X,Y=center(z,129,131) if k=='f213_1' else center(z,136,95)
    a=X-X0;d=Y-Y0
   m,n=np.indices(z.shape)
   u=map_coordinates(z,[m+d,n+a],order=1,cval=np.nan)
   rows.append([k,b,'star' if b!='f062' else 'WCS',a,d]);images.setdefault(b,[]).append(u)
 out={k:np.nanmedian(v,axis=0) for k,v in images.items()}
 return out,pd.DataFrame(rows,columns='id band method x_px y_px'.split()),images
def coords(x=172.25,y=157.25,pa=27.5):
 Y,X=np.indices((301,301));a=np.deg2rad(pa)
 return ((X-x)*np.sin(a)+(Y-y)*np.cos(a))*.05,((X-x)*np.cos(a)-(Y-y)*np.sin(a))*.05
def measure():
 t,aligns,ims=align()
 s,q=coords()
 records=[];profiles=[]
 for k,z in t.items():
  for l in np.arange(-1.6,1.601,.05):
   u=(abs(s-l)<.032)
   a=z[u&(abs(q)<.08)]
   g=z[u&(abs(q)>.52)&(abs(q)<.8)]
   profiles.append([k,round(l,3),np.nanmedian(a),np.nanmedian(g),np.nanmedian(a)/np.nanmedian(g)])
  for dx,dy,pa in [(0,0,27.5),(.7,0,27.5),(-.7,0,27.5),(0,.7,27.5),(0,-.7,27.5),(0,0,25),(0,0,30)]:
   c,b=coords(172.25+dx,157.25+dy,pa)
   for blur in [0,1.2]:
    v=smooth(z,blur) if blur else z
    for side in [-1,1]:
     mask=(c*side>.73)&(c*side<.94)
     core=v[mask&(abs(b)<.09)]
     for inner in [.45,.60,.75]:
      bg=[np.nanmedian(v[mask&(b*h>inner)&(b*h<inner+.23)]) for h in [-1,1]]
      records.append([k,side,dx,dy,pa,blur,inner,np.isfinite(core).sum(),np.nanmedian(core),*bg,np.nanmedian(core)/np.mean(bg)])
 a=pd.DataFrame(records,columns='band side dx dy pa blur sky n center left_bg right_bg ratio'.split())
 u=a[a.band.isin(['f277w','f300m','f335m'])].pivot(index=['side','dx','dy','pa','blur','sky'],columns='band',values='ratio').reset_index()
 u['interp']=u.f277w+(u.f335m-u.f277w)*.23/.58
 u['dip']=1-u.f300m/u.interp
 return dict(disk_register=aligns,disk_sample=a,disk_absorption=u,disk_trace=pd.DataFrame(profiles,columns='band offset intensity background ratio'.split()))
if __name__=='__main__':
 for k,d in measure().items():save(k,d)
