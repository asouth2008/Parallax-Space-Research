from pairsurvey import *
from astropy.coordinates import FK5
# Compare position angles to the same celestial equinox as the ephemeris.
q=pd.read_csv('records/pair_ephemeris.csv')
ref=pd.read_csv('records/pair_orbits.csv').set_index('id')
pa=[]
for r in q.itertuples():
 u=ref.loc[r.id];star=SkyCoord(u.R,u.D,unit='deg',frame=FK5(equinox='J2000'))
 comp=star.directional_offset_by(r.model_pa*np.pi/180,r.model_sep/206264.806)
 fr=FK5(equinox=Time(r.year,format='byear'))
 pa.append(star.transform_to(fr).position_angle(comp.transform_to(fr)).deg)
q['pa_date']=pa;q['angle_error']=(q.pa_date-q.pa+180)%360-180
print(q.reindex(q.angle_error.abs().nlargest(3).index).to_string(index=False))
save('pair_ephemeris',q)
records=[];assets=[]
for i,j in ids.items():
 if i==5217:continue
 for path in sorted(Path('pair').glob(str(i)+'_*.fits')):
  if path.stat().st_size<2000:continue
  f,h=fits.getdata(path,header=True);w=WCS(h);t=Time(h['DATE-OBS'][:10].replace('/','-')+'T12:00')
  a=near.loc[i];o=ref.loc[i];pos=state(o,t.byear)[:2]*o.flip
  xyz=SkyCoord(a.ra+(t.jyear-a.epoch)*a.pmRA/3.6e6/np.cos(np.radians(a.dec)),a.dec+(t.jyear-a.epoch)*a.pmDec/3.6e6,unit='deg')
  # Center on a linearly extrapolated primary. North up and east to the left.
  scale=.625
  tx,ty=np.meshgrid(np.arange(144)-71.5,71.5-np.arange(144))
  X,Y=w.world_to_pixel_values(xyz.ra.deg-tx*scale/3600/np.cos(xyz.dec.rad),xyz.dec.deg+ty*scale/3600)
  im=map_coordinates(f.astype(float),[Y,X],order=1)
  med=np.median(f);sky=mad_std(f);pk=np.max(im)
  matches=[]
  for cut in [.35,.55,.75]:
   # Thresholds relative to peak above sky. Require two distinct centers.
   n,lab,st,cen=cv2.connectedComponentsWithStats((im>med+cut*(pk-med)).astype('uint8'))
   xy=(cen[(st[:,4]>=12)&(np.arange(n)>0)]-71.5)*[-scale,-scale]
   if len(xy)<2:matches.append([None]*5);continue
   k=np.linalg.norm(xy,axis=1).argmin();m=np.linalg.norm(xy-pos,axis=1).argmin()
   if m==k or max(np.linalg.norm(xy[k]),np.linalg.norm(xy[m]-pos))>4:matches.append([None]*5);continue
   matches.append([*xy[k],*xy[m],np.linalg.norm(xy[k]-xy[m])])
  r=dict(id=i,key=path.stem,date=t.isot[:10],plate=h.get('PLATEID'),band=h.get('BANDPASS'),ra=xyz.ra.deg,dec=xyz.dec.deg,model_E=pos[0],model_N=pos[1],sep=np.linalg.norm(pos),n=sum(p[0]!=None for p in matches),min_sig=sky,sky=med,peak=pk,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),url=path.with_suffix('.fits.url').read_text())
  for l,tag in enumerate(['35','55','75']):
   for c,v0 in zip(['e1','n1','e2','n2','rho'],matches[l]):r[c+'_'+tag]=v0
  records.append(r)
  assets.append(dict(id=i,key=path.stem,date=r['date'],plate=r['plate'],p=pos.tolist(),matches=matches,img=jpg(14+232*np.arcsinh(45*np.maximum(0,im-med)/(pk-med))/np.arcsinh(45),80)))
d=pd.DataFrame(records);save('pair_images',d);pack('pairimages',assets)
print(len(d),d.n.value_counts());print(d[d.n>=2][['key','date','sep','rho_35','rho_55','rho_75']].round(3).to_string(index=False))
