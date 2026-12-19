from native14 import *
from replay14 import *
def prep():
 a=pd.read_csv(P/'gas.csv')
 cols='SOURCE_ID GAL_NAME REGION_ID RAJ2000 DECJ2000 FLAG_EDGE FLAG_STAR REGION_AREA DEPROJ_R_R25 MET_SCAL MET_SCAL_ERR BPT_NII BPT_SII BPT_OI AV AV_ERR LOGU LOGU_ERR HA6562_VEL HA6562_VEL_ERR HA6562_LUM_CORR'.split()
 cols+=[k+f for k in 'HA6562 HB4861 OIII5006 SII6716 SII6730 NII6583 OI6300 SIII9068'.split() for f in ['_FLUX','_FLUX_ERR']]
 a=a[cols].copy().sort_values('SOURCE_ID').reset_index(drop=True)
 a['clean']=(a.FLAG_EDGE==0)&(a.FLAG_STAR==0)
 a['sf']=a.clean&(a.BPT_NII==0)&(a.BPT_SII==0)&(a.BPT_OI==0)
 a['surface']=np.log10(a.HA6562_LUM_CORR/a.REGION_AREA)
 a['logL']=np.log10(a.HA6562_LUM_CORR)
 a['sn_sep']=np.nan
 for gal,path in [('NGC0628',Path('vault13/f770w.fits')),('NGC1433',P/'1433.fits')]:
  sel=a.GAL_NAME==gal;d=a[sel]
  with fits.open(path) as f:
   w=WCS(f[1].header);z=f[1].data
   x,y=w.all_world2pix(d.RAJ2000,d.DECJ2000,0)
   a.loc[sel,'x']=x;a.loc[sel,'y']=y
   if gal=='NGC1433':
    a.loc[sel,'sn_sep']=sn.separation(SkyCoord(d.RAJ2000,d.DECJ2000,unit='deg')).arcsec
    sx,sy=w.all_world2pix(sn.ra.deg,sn.dec.deg,0);assert f['WHT'].data[round(float(sy)),round(float(sx))]>0
    lo,hi=np.nanpercentile(z,[4,99.94])
    im=np.arcsinh(65*np.nan_to_num((z-lo)/(hi-lo)).clip(0,1))/np.arcsinh(65)
    im=cv2.resize(np.uint8(im[::-1]*255),(1060,990),interpolation=cv2.INTER_AREA)
    cv2.imwrite('/tmp/webb14.jpg',im)
    obj=dict(image=jpg(im),width=z.shape[1],height=z.shape[0],x=float(sx),y=float(sy),day=f[0].header['DATE-OBS'])
    gy,gx=np.mgrid[-60:61,-60:61]*.06
    xx,yy=w.all_world2pix(sn.ra.deg-gx/3600/np.cos(sn.dec.radian),sn.dec.deg-gy/3600,0)
    np.save(P/'before.npy',map_coordinates(z,[yy,xx],order=1))
    pack('host14',obj)
 a.to_csv(R/'gas_catalog.csv',index=False,float_format='%.10g')
 save('gas_sources',pd.DataFrame([dict(file=n,url=(P/(n+'.url')).read_text().strip(),sha256=digest(P/n)) for n in ['1433.fits','gas.csv','muse.pdf']]))
 print(a.query('clean').nsmallest(3,'sn_sep')[['SOURCE_ID','sn_sep','sf','logL','HA6562_VEL','MET_SCAL']])
if __name__=='__main__':prep()
