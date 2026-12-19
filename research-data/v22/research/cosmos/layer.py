from ray import *
from astropy.constants import G
import cv2 as cv
D=cos.angular_diameter_distance(zL)
crit=(c*c/(4*np.pi*G*D)).to_value(u.Msun/u.kpc**2)
ka=fits.getdata(fil('cats','kappa'));sc=(abs(h['CDELT1'])*u.deg).to_value(u.rad)*D.to_value(u.kpc)
y,x=np.ogrid[:ka.shape[0],:ka.shape[1]];r=np.hypot(x+1-h['CRPIX1'],y+1-h['CRPIX2'])*sc
rows=[]
for a in [50,100,150,200,250,300,500]:
 k=ka[r<=a];rows.append([a,sc,len(k),k.mean(),np.sum(k,dtype=float)*sc**2*crit])
print(crit,rows);pd.DataFrame(rows,columns='radius_kpc pixel_kpc n mean_Kinf projected_total_Msun'.split()).to_csv('lens/mass.csv',index=False)
state=np.load('lens/registration.npy')
u=WCS(naxis=2);u.wcs.crval=[(14/60+18.28/3600)*15,-30-22/60-44.51/3600];u.wcs.crpix=[1,1];u.wcs.cdelt=[1/3600]*2;u.wcs.ctype=['RA---TAN','DEC--TAN']
im=cv.imread('raw/abell.jpg',cv.IMREAD_REDUCED_COLOR_4)
def image(wide,N,f):
 grid=np.linspace(-wide,wide,N);X,Y=np.meshgrid(grid,grid[::-1]);xy=np.c_[X.ravel(),Y.ravel()]
 world=w.all_pix2world(xy/(abs(h['CDELT1'])*3600)+w.wcs.crpix-1,0)
 vv=u.all_world2pix(world,0)@state[:,:2].T+state[:,2]
 out=cv.remap(im,vv.reshape(N,N,2).astype('f'),None,cv.INTER_AREA)
 cv.imwrite('lens/'+f+'.jpg',out,[cv.IMWRITE_JPEG_QUALITY,93])
image(93,900,'light')
