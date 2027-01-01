"""Independent fields around the v32 M33 center, WCS and 12 azimuthal controls. No expansion fit."""
from fields31 import *
from astropy.coordinates import SkyCoord
from astropy import units as u
RA,DEC=23.531934951728136,30.774572079394588
c=SkyCoord(RA,DEC,unit='deg')
A,D=[SkyCoord(a,b,unit=(u.hourangle,u.deg)) for a,b in [('01:34:08.37','+30:46:33.2'),('01:34:10.02','+30:47:14.9')]]
def xy(p):
 v=c.position_angle(p).rad;d=c.separation(p).arcsec
 return [d*np.sin(v),d*np.cos(v)]
def gz(p,hst=False,ra=RA,dec=DEC,n=225,s=.08):
 if 'jw' in p:return sw(p,ra,dec,s,n)[0]
 with fits.open(next(R.glob(p+'*fits')))as f:
  h=f[int(hst)];w=WCS(h.header).celestial
  x,y=w.world_to_pixel_values(*coords(ra,dec,n,s))
  v=map_coordinates(h.data,[y,x],order=1,cval=np.nan)
  if hst:v[map_coordinates(f['WHT'].data,[y,x],order=1,cval=0)<=0]=np.nan
  return v
paths={'Xsoft':'chandra_soft','Xhard':'chandra_hard','Xbroad':'chandra_broad','SII':'sii_flux','Ha':'ha_flux','L':'m33-fixbeam-20cm','C':'m33-fixbeam-6cm','Blue':'hst*475w','Red':'hst*814w','M77':'jw09622-o009*f770w','M10':'jw09622-o009*f1000w','M21':'jw09622-o009*f2100w'}
def main():
 y,x=np.mgrid[225:-226:-1,225:-226:-1]*.08
 z={k:gz(p,k in ['Blue','Red'])for k,p in paths.items()}
 print('coverage',{k:np.isfinite(a).mean() for k,a in z.items()})
 grid(z,'m33.jpg',270,4)
 p0=np.array(xy(A));rho=np.linalg.norm(p0);angle=c.position_angle(A).rad
 print(xy(A),rho,np.rad2deg(angle),xy(D))
 row=[];delta=[];peaks=[];af={}
 # Smoothing bracket only. Start from native optical maps. Broad X-ray mosaic FWHM uncertain.
 for res in [0,6,8]:
  psf=dict(Xsoft=3.,Xhard=3.,Xbroad=3.,SII=2.8,Ha=2.8,L=5.9,C=5.9,Blue=.1,Red=.1,M77=.27,M10=.33,M21=.67)
  t={k:smooth(a,np.sqrt(max(res**2-psf[k]**2,.01))/.1884,.9) for k,a in z.items()}
  ok=np.logical_and.reduce([np.isfinite(v)for v in t.values()])
  points=[]
  for i in range(12):
   a=angle+i*np.pi/6;cx,cy=rho*np.sin(a),rho*np.cos(a)
   select=(np.hypot(x-cx,y-cy)<2.52)
   assert ok[select].mean()>.97
   obj=dict(beam=res,idx=i,pa=np.rad2deg(a)%360,east=cx,north=cy,valid=ok[select].mean(),**{k:np.mean(v[select&ok])for k,v in t.items()})
   obj.update(S_H=obj['SII']/obj['Ha']);row.append(obj);points.append(obj)
  for k in list(t)+['S_H']:
   vals=np.array([r[k]for r in points]);controls=vals[1:]
   delta.append(dict(beam=res,band=k,value=vals[0],rank=1+int((controls>=vals[0]).sum()),median=np.median(controls),mad=mad(controls)))
  if res==6:
   for k in ['Xsoft','Ha','M77','L','C']:
    a=t[k];iy,ix=np.unravel_index(np.nanargmax(np.where(np.hypot(x-p0[0],y-p0[1])<6,a,np.nan)),x.shape)
    peaks.append(dict(band=k,east=x[iy,ix],north=y[iy,ix],offset=np.hypot(x[iy,ix]-p0[0],y[iy,ix]-p0[1])))
   save([t['M77'],t['Ha'],t['Xsoft']],'joint',320,84)
   # Sensitivity to registration of the Chandra image.
   for shift in [0,1,2]:
    v=[]
    for phi in np.arange(12)*np.pi/6:
     scores=[np.mean(t['Xsoft'][np.hypot(x-r['east']-shift*np.sin(phi),y-r['north']-shift*np.cos(phi))<2.52])for r in points]
     v.append(1+int(np.sum(np.array(scores[1:])>=scores[0])))
    af[shift]=[min(v),max(v)]
 for k in ['Xsoft','S_H','Ha','M77','M21','C','L']:print(k,[(r['beam'],r['rank'],'%.4g'%r['value'],'%.4g'%r['median'])for r in delta if r['band']==k])
 # Exclude sectors containing or grazing the optical circle at the v32 rim.
 old=list(csv.DictReader(open(B/'v32/shell.csv')))
 cut=[]
 for band in ['770w','1000w','2100w']:
  for deg in [(30,60),(30,60,90),(0,30,60,90)]:
   d=[float(r['rise'])for r in old if r['band']==band and float(r['radius'])==9 and int(r['pa'])not in deg]
   cut.append(dict(band=band,excluded=list(deg),rise=np.median(d),positive=int(sum(v>0 for v in d))))
 print(cut[:3],af)
 save([z['Red'],(z['Blue']+z['Red'])/2,z['Blue']],'opt',400,81)
 save([z['M21'],z['M10'],z['M77']],'dust',400,86)
 save([z['SII'],z['Ha'],z['Xsoft']],'shocks',350,80)
 # Wide optical/X-ray field explicitly includes the second remnant.
 xx=[gz(paths[k],False,RA+.003,DEC+.005,260,.16)for k in ['SII','Ha','Xsoft']]
 save(xx,'wide',335,82)
 table('rim.csv',row);dump('rim.json',dict(ra=RA,dec=DEC,A=xy(A),D=xy(D),arc=rho,pa=np.rad2deg(angle),summary=delta,peaks=peaks,omit=cut,offsets=af))
if __name__=='__main__':main()
