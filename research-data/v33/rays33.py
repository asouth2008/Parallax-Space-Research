"""An image-only mass family tested on independent clocks. No clock or dispersion enters the fit."""
from fields31 import *
from scipy.optimize import minimize
from astropy.cosmology import FlatLambdaCDM
from astropy.coordinates import SkyCoord
from astropy import units as u
from scipy.ndimage import shift
# Shalyapin et al. arXiv:2206.09266 Table 8, west and north in arcsec with A=0
H=np.array([[0.,0.],[-1.1683,-.4137],[1.2432,-.0988],[.3383,-3.2343],[.1632,-2.0562]])
RA,DEC=26.79235291666667,46.51180833333334
c=299792.458;G=4.30091e-6;asec=np.pi/648000
cosmo=FlatLambdaCDM(H0=70,Om0=.3,Tcmb0=0)
def model(f,slope,l=.678,s=2.357):
 x,y=f.T;r=np.hypot(x,y);g=r**(1-slope)
 m=np.vstack([np.column_stack([x*g,x,y,g*0+1,g*0]),np.column_stack([y*g,-y,x,g*0,g*0+1])])
 a,p,q,b,d=np.linalg.lstsq(m,np.r_[x,y],rcond=None)[0]
 residual=np.linalg.norm(m@[a,p,q,b,d]-np.r_[x,y])/2
 phi=.5*((x-b)**2+(y-d)**2)-a*r**(3-slope)/(3-slope)-.5*p*(x*x-y*y)-q*x*y
 dl,ds=[cosmo.angular_diameter_distance(z).value*1e3 for z in (l,s)]
 dls=ds-dl*(1+l)/(1+s);t=(1+l)*dl*ds/dls*3.08567758149e16/c/86400*asec**2
 te=a**(1/(slope-1));R=te*asec*dl
 return dict(slope=slope,theta=te,kpc=R,mass=c*c/(4*G)*R*te*asec*ds/dls,sis=c*np.sqrt(te*asec*ds/dls/(4*np.pi)),rms=residual,shear=np.hypot(p,q),beta=[b,d],days=((phi-phi[0])*t).tolist(),dl=dl,ds=ds,dls=dls,clock=t)
def centres(z,rin,rout):
 # inversion symmetry in the unmasked wings. Keep the set of pixels fixed vs translation.
 ys,xs=np.mgrid[-44:45:2,-44:45:2]*.01
 def m(x,y):
  return map_coordinates(z,[360-100*y,360+100*x],order=1,cval=np.nan)
 result=[]
 for i,(x,y) in enumerate(H+[-.24,1.33]):
  r=np.hypot(xs,ys);select=(r>=rin)&(r<=rout)
  if i==4:select=(r>.06)&(r<.35)
  u,v=xs[select],ys[select]
  def loss(p):
   a=m(p[0]+u,p[1]+v);b=m(p[0]-u,p[1]-v)
   return np.nanmean((np.arcsinh(a/4)-np.arcsinh(b/4))**2)
  best=minimize(loss,[x,y],bounds=[(x-.06,x+.06),(y-.06,y+.06)],method='Powell',tol=1e-6)
  result.append(best.x)
 return np.array(result)
def screen():
 theta=SkyCoord(10.68471,41.26875,unit='deg').separation(SkyCoord(RA,DEC,unit='deg')).rad
 rows=[]
 for m in json.load(open(B/'cosmos/assets/evidence29'))['gravity']['models']:
  if m['kind']!='NFW':continue
  D=m['D'];p=D*np.sin(theta);l=D*np.cos(theta);r=m['rscale'];x=p/r
  # Untruncated spherical NFW projection. Source and geometric lens very distant wrt M31
  surface=m['A']/(2*np.pi*r*r)*(1-np.arccos(1/x)/np.sqrt(x*x-1))/(x*x-1)
  rows.append(dict(D=D,baryon=m['n'],impact=p,range=l,theta=np.rad2deg(theta),a_d_pc=l*1000*asec*np.linalg.norm(H[3]),surface=surface,kappa=4*np.pi*G*surface*l/c**2))
 return rows
def main():
 rows=[];profiles=[];images=[];ref=None
 for b,r in [('150',.07),('356',.17)]:
  z,w=sw('jw09637*f'+b,step=.01,n=360)
  maps=[centres(z,r+v,.33+v) for v in (0,.04,-.03)]
  a=maps[0];delta=np.median(a[:4]-H[:4],axis=0);rel=a-delta
  yy,xx=np.mgrid[-360:361,-360:361]*.01
  for i,(x,y)in enumerate(a):
   ok=np.hypot(xx-x,yy+y)<.15
   rows.append(dict(band=b,image='ABCDG'[i],west=x,north=y,RA=RA-x/3600/np.cos(np.deg2rad(DEC)),Dec=DEC+y/3600,wH=H[i,0],nH=H[i,1],mask=1-np.isfinite(z[ok]).mean(),err_mas=1000*np.linalg.norm(rel[i]-H[i]),range_mas=1000*max(np.linalg.norm(k[i]-a[i])for k in maps)))
  if ref is None:ref=delta
  images.append(shift(z,[(delta[1]-ref[1])*100,(ref[0]-delta[0])*100],order=1,cval=np.nan))
  for j in [1.75,2,2.25]:profiles.append(dict(set=b,**model(a[:4]-a[4],j)))
 for j in [1.75,2,2.25]:profiles.append(dict(set='GH',**model(H[:4]-H[4],j)))
 for x in profiles:print(x['set'],x['slope'],x['rms'],x['sis'],x['days'])
 # Mass/light offset sensitivity grid (not confidence limits). 
 for p in profiles:
  if p['set']!='GH':continue
  t=np.array([model(H[:4]-H[4]+.04*np.array([np.cos(v),np.sin(v)]),p['slope'])['days'][3]for v in np.arange(16)*np.pi/8])
  p['offset']=[t.min(),t.max()]
 print('matches',[(i['image'],i['band'],round(i['err_mas'],1),round(i['range_mas'],1),round(i['mask'],3))for i in rows])
 print(screen()[0],screen()[-1])
 for name,z in zip(['short','long'],images):
  # log image to show diffraction and lens. Preserve missing values.
  v=np.arcsinh(z/.32)
  save([v*.98,v,v],name,370,82)
 save([np.arcsinh(images[1]/.3),np.arcsinh(images[0]/1.),np.arcsinh(images[0]/.25)],'rays',380,84)
 table('sight.csv',rows);table('screen.csv',screen())
 dump('quad.json',dict(ra=RA,dec=DEC,rows=rows,models=profiles,screen=screen(),clocks=[cosmo.lookback_time(z).value for z in (.678,2.357,.375,.725)],test=[.2,-6.4,170.5],error=[3.9,4.4,7]))
if __name__=='__main__':main()
