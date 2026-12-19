from skynodes import *
from astropy import constants as K
from m92get import V,url
au=K.au.value/1000;sun=K.R_sun.value/1000;earth=K.R_earth.value/1000
p=pd.read_csv(R/'planets.csv')
p=p.query('tran_flag==1 & pl_rade>0 & pl_radelim==0 & st_rad>0 & pl_trandep>0 & pl_controv_flag==0 & pl_rade_calc==0')[['pl_name','hostname','st_rad','pl_rade','pl_trandep','pl_orbper','sy_dist']].copy()
p['ratio']=p.pl_rade*earth/(p.st_rad*sun)
p['depth']=100*np.minimum(p.ratio,1)**2
p['fold']=p.pl_trandep/p.depth
print(len(p),p.fold.median(),p.fold.between(.8,1.2).sum(),p.query("hostname=='TRAPPIST-1'").round(5).to_string(index=False))
print(p.nlargest(3,'ratio'))
save('transit_geometry',p)
m=pd.read_csv(R/'satellites.csv')
d=pd.read_csv(R/'orbit_energy.csv').query('hostname=="Sun"').merge(pd.read_csv(R/'jpl_physics.csv'),left_on='pl_name',right_on='planet')
s=m.query('radius_km>0 and ecc>=0 and ecc<1')[['planet','moon','code','radius_km','a_km','ecc']].merge(d[['planet','near_au','far_au','radius_km']].rename(columns={'radius_km':'planet_radius'}))
s['max_ratio']=s.radius_km/(s.a_km*(1-s.ecc)-s.planet_radius)*(s.far_au*au-s.planet_radius)/sun
s['min_ratio']=s.radius_km/(s.a_km*(1+s.ecc)-s.planet_radius)*(s.near_au*au-s.planet_radius)/sun
assert s.min_ratio.min()>0
s['type']=np.where(s.max_ratio<1,'Smaller',np.where(s.min_ratio>1,'Larger','Both'))
print(s[['moon','min_ratio','max_ratio','type']].round(3).to_string(index=False))
save('shadow_angles',s)
pack('shadows',dict(moons=compact(s,8),planets=compact(p,8),sun=sun,au=au,earth=earth,solar=compact(d[['planet','radius_km']],4)))
imgs=[];src=[]
for f in sorted(V.glob('STSCI*.jpeg')):
 v=cv2.imread(str(f));v=cv2.resize(v,(min(v.shape[1],1250),round(v.shape[0]*min(1,1250/v.shape[1]))),interpolation=cv2.INTER_AREA)
 imgs.append(jpg(v));src.append(dict(name=f.name,url='https://science.nasa.gov/wp-content/uploads/2023/02/'+f.name,sha256=hashlib.file_digest(f.open('rb'),'sha256').hexdigest()))
pack('m92',imgs)
for k in ['orbits','parameter']:
 f=V/(k+'.html');src.append(dict(name=f.name,url='https://people.smp.uq.edu.au/HolgerBaumgardt/globular/'+f.name,sha256=hashlib.file_digest(f.open('rb'),'sha256').hexdigest()))
save('halo_sources',pd.DataFrame(src))
