import warnings
warnings.filterwarnings('ignore')
import numpy as np,cv2 as cv,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from astropy.cosmology import Planck18 as cos
from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree
a=fits.open('raw/jades.fits');t=a[1].data
cols='Unique_ID NIRSpec_ID NIRCam_DR5_ID Field RA_TARG Dec_TARG z_Spec z_Spec_flag ObsDate'.split()
df=pd.DataFrame({k:t[k].tolist() for k in cols})
print(df.z_Spec_flag.value_counts())
for n in [2,3,4,5]:
 h=a[n]
 assert (h.data['Unique_ID']==t['Unique_ID']).all()
 keys=[k for k in h.columns.names if k.endswith('_flux') or k.endswith('_flux_err')]
 sub=pd.DataFrame({k:h.data[k].tolist() for k in ['Unique_ID']+keys})
 sub.to_parquet('records/'+h.name+'.parquet',index=False)
 for k in ['O3_5007','HBaB_4861','O2_3727','Ne3_3869','HBaA_6563','He2_4686','C3_1907','O3_4363']:
  if k+'_flux' in sub:
   f=sub[k+'_flux'];e=sub[k+'_flux_err']
   df[k+'_'+str(n)]=(f/e).where((f>0)&(e>0))
 if n==4:
  for k in ['O3_5007','HBaB_4861']:df[k+'_flux']=sub[k+'_flux']
df['R3']=df.O3_5007_flux/df.HBaB_4861_flux
fld=(df.z_Spec_flag.isin(['A','B','C']))&(df.z_Spec>0)
df.loc[fld,'comoving_Mpc']=cos.comoving_distance(df.z_Spec[fld].to_numpy()).value
df.loc[fld,'lookback_Gyr']=cos.lookback_time(df.z_Spec[fld].to_numpy()).value
w=WCS(naxis=2);w.wcs.crval=[(3+32/60+39.55/3600)*15,-27-47/60-6.4/3600];w.wcs.crpix=[1,1];w.wcs.cdelt=[1/3600]*2;w.wcs.ctype=['RA---TAN','DEC--TAN']
p=np.array(w.all_world2pix(df.RA_TARG,df.Dec_TARG,0)).T
p[~np.isfinite(p)]=1e6
im=cv.imread('raw/webb.jpg',cv.IMREAD_REDUCED_COLOR_2)
g=cv.cvtColor(im,cv.COLOR_BGR2GRAY);b=cv.GaussianBlur(g,(0,0),1.25);b=cv.subtract(b,cv.GaussianBlur(b,(0,0),8))
y,x=np.where((b==cv.dilate(b,np.ones((11,11),'uint8')))&(b>30));q=np.c_[x,y];tr=cKDTree(q)
r=np.deg2rad(299);B=np.array([[-np.cos(r),-np.sin(r)],[np.sin(r),-np.cos(r)]])/.06
v=p@B+np.array([im.shape[1],im.shape[0]])/2
d,j=tr.query(v);k=d<26
ht=np.histogram2d(*(q[j]-v)[k].T,bins=26,range=[[-26,26],[-26,26]])[0]
v+=np.array(np.unravel_index(ht.argmax(),ht.shape))*2-25
print('rough',len(q),k.sum(),ht.max())
for thr in (9,6,4,3,2.5):
 d,j=tr.query(v);k=d<thr
 M,mask=cv.estimateAffinePartial2D(p[k],q[j[k]].astype('f'),ransacReprojThreshold=min(thr,2.5))
 print(k.sum(),mask.sum(),np.median(d[k]),M)
 v=p@M[:,:2].T+M[:,2]
df['x']=v[:,0];df['y']=v[:,1];df['inside']=((v>70)&(v<np.array([im.shape[1],im.shape[0]])-70)).all(1)
df.to_csv('records/JADES.csv',index=False)
print(fld.sum(),df.inside.sum(),df[fld].z_Spec.max())
z=df[fld&df.inside&(df.z_Spec_flag=='A')&(df.z_Spec>1)]
c=SkyCoord(z.RA_TARG,z.Dec_TARG,unit='deg');rows=[]
for i,j in sorted(cKDTree(p[z.index]).query_pairs(12)):
 m,n=z.iloc[i],z.iloc[j];sep=c[i].separation(c[j]).arcsec;red=(m.z_Spec+n.z_Spec)*.5
 dv=299792.458*abs(m.z_Spec-n.z_Spec)/(1+red);kpc=sep*cos.kpc_proper_per_arcmin(red).value/60
 if dv<500 and 0.8<sep and kpc<50:rows.append([m.Unique_ID,n.Unique_ID,m.z_Spec,n.z_Spec,sep,kpc,dv,m.R3,n.R3])
pd.DataFrame(rows,columns='ID1 ID2 z1 z2 arcsec projected_kpc dv_kms R3raw1 R3raw2'.split()).to_csv('records/pairs.csv',index=False)
print(len(rows))
for r in rows[:10]:print(r[0],r[1],np.round(r[2:],4))
print(z[(z.HBaB_4861_4>5)&(z.O3_5007_4>5)].sort_values('R3',ascending=False)[['Unique_ID','RA_TARG','Dec_TARG','z_Spec','R3','HBaB_4861_4','O3_5007_4']].head())
