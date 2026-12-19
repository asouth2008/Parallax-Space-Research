from skynodes import *
from scipy.spatial import ConvexHull
from astropy import constants as K
from probe12 import V,base,fetch
m=pd.read_csv(R/'shadow_angles.csv').query("moon=='Pandora'").iloc[0]
rp=pd.read_csv(R/'jpl_physics.csv').query("planet=='Saturn'").equatorial_radius_km.iloc[0]
p=V/'pandora_30k_plt.tab'
if not p.exists():fetch('data/'+p.name)
assert int(p.open().readline().split()[0])==13564
w=np.loadtxt(p,skiprows=1,max_rows=13564)
print(w.min(0),w.max(0),np.ptp(w,axis=0))
a=m.a_km*(1-m.ecc);ang=np.arcsin(rp/a);r=np.linalg.norm(w,axis=1).max();S=K.R_sun.value/1000/(m.far_au*K.au.value/1000+rp)
# A vector (-sin beta,0,cos beta) is perpendicular to the viewing ray for beta=atan(nz/nx).
# Bin a continuous range, bound the change in support of each vertex by its radius times the angle.
N=2048;step=ang/N;beta=np.linspace(-ang+step/2,ang-step/2,2*N)
lo=np.maximum(abs(beta)-step/2,0);d=a*np.cos(lo)-np.sqrt(np.maximum(0,rp**2-(a*np.sin(lo))**2))
h=w[ConvexHull(w[:,[0,2]]).vertices]
v=h[:,2,None]*np.cos(beta)-h[:,0,None]*np.sin(beta)
t=pd.DataFrame(dict(beta_deg=np.degrees(beta),nearest_km=d,width_km=np.ptp(v,axis=0),solar_min_km=2*S*(d-r)))
for pad in [0,.3,1]:
 # Extra terms allow angle binning, perspective and a trial vertex displacement.
 t['bound_'+str(int(pad*10))]=(t.width_km+r*step+2*pad)/(2*S*(d-r-pad))
print(t.iloc[t.bound_3.idxmax()]);print(t.max())
save('pandora_width',t)
# Ordered outline of projected triangular mesh on the central sightline, via radial envelope.
f=np.loadtxt(p,skiprows=13565,dtype=int);print(f.shape,f.min(),f.max());assert f.min()==0 and f.max()==13563
img=np.zeros((1201,1201),np.uint8)
for tri in f:cv2.fillConvexPoly(img,np.rint(w[tri,1:]*[12,-12]+600).astype(np.int32),255)
outline=max(cv2.findContours(img,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],key=cv2.contourArea)
yz=(cv2.approxPolyDP(outline,.85,True)[:,0]-600)/12
print('max',np.linalg.norm(yz,axis=1).max())
pack('pandora',dict(yz=yz.round(3).tolist(),width=np.ptp(w[:,2]),sun_min=2*S*(a-rp),limit=t.bound_0.max(),pad=t.bound_3.max(),eq=rp,test=compact(t.iloc[::16],6)))
