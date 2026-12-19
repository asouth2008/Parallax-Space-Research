from skynodes import *
def get(k):return pd.read_csv(R/(k+'.csv'))
a=get('jpl_summary').query('code==501').iloc[0];b=get('pair_orbits').query('id==5217').iloc[0]
p=get('planet_light').query('pl_name=="Proxima Cen b"').iloc[0]
o=get('orion_geometry').iloc[0];g=get('rotation').query("name=='NGC3109' and idx==24").iloc[0]
s=get('rotation_inference').query("name=='NGC3109' and idx==24").iloc[0]
j=get('nebular_lines').query("Unique_ID=='goods-n-mediumjwst_33'").iloc[0]
c=get('cosmos_depth').query("Id_specz==452485").iloc[0]
v=[]
def emit(k,key,item,x,n,unit):v.append([k,key,item,float(x),n,unit])
emit(0,'satellites/501','Io · semimajor axis',get('satellites').query('code==501 and primary_epoch==1').iloc[0].a_km,1,'km')
emit(0,'jpl_summary/501','Jupiter system · two-body GM',a.inferred_gm/1e6,3,'million km³/s²')
emit(1,'pair_orbits/5217','61 Cygni · semimajor axis',b.a*b.d,1,'AU')
emit(1,'pair_orbits/5217','Pair · inferred mass',b.mass,3,'M☉')
emit(2,'planet_light/Proxima Cen b','Incident power per area',p.flux_a,2,'× Earth')
emit(2,'planet_light/Proxima Cen b','Ideal blackbody',p.blackbody_a_K,.5,'K')
emit(3,'orion_geometry/H2/1','Orion · transverse speed',o.tangential_kms,1,'km/s')
emit(3,'orion_geometry/H2/1','Years to closest alignment',o.back_years,0,'yr back')
emit(4,'rotation/NGC3109/24','Outer · spherical mass proxy',s.spherical_mass_msun/1e9,1,'billion M☉')
emit(4,'rotation/NGC3109/24','Centripetal acceleration',g.observed_ms2*1e12,-1,'pm/s²')
emit(4,'rotation/NGC3109/24','Circular period',s.orbital_myr,1,'Myr')
emit(5,'nebular_lines/goods-n-mediumjwst_33','Hα · aperture luminosity',10**(j.log_Lha5-41),2,'× 10⁴¹ erg/s')
emit(5,'nebular_lines/goods-n-mediumjwst_33','Hα / Hβ',j.balmer5,0,'ratio')
emit(6,'cosmos_depth/452485','Transverse scale',c.kpc_arcsec,1,'kpc/″')
emit(6,'cosmos_depth/452485','Rest wavelength',c.emitted_um,0,'μm')
t=pd.DataFrame(v,columns='section source_key quantity baseline exponent unit'.split());save('scale_laws',t)
pack('scaleLaws',v)
