from mapdata import *
import cv2 as cv
os.makedirs('assets',exist_ok=True)
def write(name,df):
 df=df[df.d.gt(0)&df.ra.notna()&df.dec.notna()].copy()
 s=SkyCoord(df.ra.values,df.dec.values,unit='deg').galactic
 df['l']=s.l.deg;df['b']=s.b.deg
 df.to_csv('records/'+name+'.csv',index=False)
 print(name,df.shape,df.d.min(),df.d.max());print(df.head(1).to_string(index=False))
 df=df.round({'l':5,'b':5,'ra':6,'dec':6,'d':5,'v':4,'rv':3,'col':2,'vx':5,'vy':5,'vz':5,'z':6,'time':5,'mag':2})
 Path('assets/'+name).write_text(df.to_json(orient='split',index=False))
a=read('cns');a=a[N(a.plx)>0].copy()
nm={'3591':'Proxima Centauri','3627':'Alpha Centauri','4449':'Barnard’s Star','2194':'WISE 0855','2674':'Wolf 359','2696':'Lalande 21185','1676':'Sirius A','1675':'Sirius B','905':'Epsilon Eridani','2890':'Ross 128','4678':'Ross 154','5844':'Ross 248'}
s=SkyCoord(ra=N(a.RAJ2000).values*u.deg,dec=N(a.DEJ2000).values*u.deg,distance=(1000/N(a.plx)).values*u.pc,pm_ra_cosdec=N(a.pmRA).values*u.mas/u.yr,pm_dec=N(a.pmDE).values*u.mas/u.yr,radial_velocity=N(a.RV).values*u.km/u.s)
vel=s.galactic.velocity.d_xyz.value.T
print('full motions',np.isfinite(vel).all(1).sum())
stars=pd.DataFrame(dict(name=a.CNS5.map(nm).fillna('CNS5 '+a.CNS5),ra=N(a.RAJ2000),dec=N(a.DEJ2000),d=1000/N(a.plx),mag=N(a.Gmag).fillna(N(a.GHIPmag)),col=N(a.BPmag)-N(a.RPmag),rv=N(a.RV),pmRA=N(a.pmRA),pmDec=N(a.pmDE),epoch=N(a.Epoch),vx=vel[:,0],vy=vel[:,1],vz=vel[:,2],id=a.CNS5))
write('near',stars.sort_values('d'))
a=read('oc')
write('disc',pd.DataFrame(dict(name=a.Cluster.str.replace('_',' '),ra=N(a.RA_ICRS),dec=N(a.DE_ICRS),d=N(a.DistPc)/1000,pmRA=N(a['pmRA*']),pmDec=N(a.pmDE),logAge=N(a.AgeNN),count=N(a.nbstars07))))
a=read('lg')
s=SkyCoord(a.RAJ2000.tolist(),a.DEJ2000.tolist(),unit=('hourangle','deg'))
write('group',pd.DataFrame(dict(name=a.Name,ra=s.ra.deg,dec=s.dec.deg,d=N(a.D),rv=N(a.HRV),FeH=N(a['[Fe/H]']),type=a.MType)))
a=read('mr')
cos=Planck18;cz=N(a.cz);t=np.linspace(0,15,30001);ds=cos.comoving_distance(t).value;ts=cos.lookback_time(t).value
write('web',pd.DataFrame(dict(name='2MASS '+a.ID,ra=N(a.RAJ2000),dec=N(a.DEJ2000),d=np.interp(cz/299792.458,t,ds),cz=cz,mag=N(a.Kcmag)))[cz.between(1000,20000)])
a=read('qz')
gal=[pd.DataFrame(dict(name='SDSS J'+a.SDSS,ra=N(a.RAJ2000),dec=N(a.DEJ2000),z=N(a.z)))]
a=read('high');s=SkyCoord(a.RAJ2000.tolist(),a.DEJ2000.tolist(),unit=('hourangle','deg'))
gal.append(pd.DataFrame(dict(name='HSC '+a.HSC,ra=s.ra.deg,dec=s.dec.deg,z=N(a.zsp))))
a=pd.read_csv('records/JADES.csv');a=a[a.z_Spec_flag.isin(['A','B','C'])]
gal.append(pd.DataFrame(dict(name=a.Unique_ID,ra=a.RA_TARG,dec=a.Dec_TARG,z=a.z_Spec)))
a=pd.concat(gal,ignore_index=True);a=a[a.z.between(.01,15)]
a['d']=np.interp(a.z,t,ds)/1000;a['time']=np.interp(a.z,t,ts)
write('deep',a)
lines=open('raw/planet').read();lines=lines[lines.index('Mercury   0.38709927'):].splitlines()[:16]
elements=[list(map(float,l.split()[-6:])) for l in lines]
Path('assets/elements').write_text(json.dumps(elements))
for i,key in enumerate('sun mercury venus_atmosphere earth_daymap mars jupiter saturn uranus neptune'.split()):
 im=cv.imread('raw/'+key+'.jpg')
 cv.imwrite('assets/%s.jpg'%i,cv.resize(im,(512,256),interpolation=cv.INTER_AREA),[cv.IMWRITE_JPEG_QUALITY,88])
