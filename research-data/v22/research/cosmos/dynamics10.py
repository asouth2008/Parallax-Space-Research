from skynodes import *
def read(n):return pd.read_csv(R/(n+'.csv'))
p=read('planets');a=read('planet_light')
good=p.pl_orbeccen.ge(0)&p.pl_orbeccen.lt(1)&p.pl_orbeccenlim.eq(0)&p.pl_orbsmaxlim.eq(0)&p.pl_orbsmax.gt(0)
s=p.loc[good,['pl_name','hostname','pl_orbsmax','pl_orbeccen','pl_orbper','pl_orbperlim']].copy()
s.loc[s.pl_orbperlim.ne(0),'pl_orbper']=np.nan;s=s.drop(columns='pl_orbperlim').merge(a[['pl_name','flux_a']],on='pl_name',validate='1:1');s['model']='archive'
e=np.array(json.loads(Path('assets/elements').read_text()))[::2]
solar=pd.DataFrame(dict(pl_name=['Mercury','Venus','Earth','Mars','Jupiter','Saturn','Uranus','Neptune'],hostname='Sun',pl_orbsmax=e[:,0],pl_orbeccen=e[:,1],pl_orbper=read('jpl_physics').year_y.iloc[:8].values*365.25,flux_a=e[:,0]**-2,model='J2000 reference'))
s=pd.concat([solar,s],ignore_index=True);e=s.pl_orbeccen
s['near_au']=s.pl_orbsmax*(1-e);s['far_au']=s.pl_orbsmax*(1+e)
s['swing']=((1+e)/(1-e))**2
s['light_swing_sec']=499.004784*(s.far_au-s.near_au)
s['tide_swing']=s['swing']**1.5
s['half_fraction']=(np.arccos(e)-e*np.sqrt(1-e**2))/np.pi
s['half_hours']=s.half_fraction*s.pl_orbper*24
s['avg']=s.flux_a/np.sqrt(1-e**2)
save('orbit_energy',s)
print(s[s.pl_name.isin(['HD 80606 b','Earth','Mercury','Proxima Cen b'])].to_string(index=False))
print('orbits',len(s)-8,s.iloc[8:].avg.count(),(s.iloc[8:].swing>10).sum(),(s.iloc[8:].half_fraction<.1).sum())
# Independent numerical integration. Keplerian time weights dt/dE and flux at each step.
for v in e.nlargest(10):
 E=np.linspace(-np.arccos(v),np.arccos(v),4097);assert abs(np.trapezoid(1/(1-v*np.cos(E)),E)*np.sqrt(1-v*v)/(2*np.pi)-.5)<1e-6
g=read('dispersion_gravity').merge(read('lvdb')[['key','host','M_V','mass_HI','mass_HI_ul','metallicity','distance_host','vlos_sigma_em','vlos_sigma_ep','rhalf_sph_physical_em','rhalf_sph_physical_ep']])
GMsun=1.3271244e20;pc=3.08567758149137e16
g['light']=10**(-.4*(g.M_V-4.83));g['g1']=GMsun*g.light/2/(g.r3_pc*pc)**2
g['sigma_fraction']=g[['vlos_sigma_em','vlos_sigma_ep']].max(axis=1,skipna=False)/g.vlos_sigma
g['r_fraction']=g[['rhalf_sph_physical_em','rhalf_sph_physical_ep']].max(axis=1,skipna=False)/(g.r3_pc*.75)
g['subset']=g.sigma_fraction.le(.2)&g.r_fraction.le(.2)&g.mass_HI.isna()&g.mass_HI_ul.notna()&(10**g.mass_HI_ul<.2*g.light)
def rel(t):return t/(-np.expm1(-np.sqrt(t/1.2e-10)))
for r in [1,2,3]:
 g['pred'+str(r)]=rel(r*g.g1);g['dex'+str(r)]=np.log10(g.g_half/g['pred'+str(r)])
print('dwarfs',len(g),g.subset.sum(),g[g.subset][['dex1','dex2','dex3']].median(),g[g.subset].dex2.abs().median())
print(g[g.key.eq('draco_1')].T)
save('dwarf_relation',g.rename(columns={'mass_hi':'mass_upper'}))
d=read('rotation').merge(read('rotation_inference'),on=['name','idx'])
print('disks',len(d),d.name.nunique())
# link measured emission lines to photon arrival times, wavelengths and source age
n=read('nebular_lines');z=n.z_Spec.values;w=n[['Unique_ID','z_Spec']].copy()
w['age_gyr']=cos.age(z).value;w['dilation']=1+z
w['year_rest_days']=365.25/(1+z)
w['ha_um']=.65646*(1+z);w['o3_um']=.500824*(1+z);w['hb_um']=.48627*(1+z)
w['both_oxygen']=n.oxygen_dex.notna();w['both_balmer']=n.balmer_dex.notna()
w['joint']=w.both_oxygen&w.both_balmer
w['agree']=w.joint&n.oxygen_dex.abs().lt(.1)&n.balmer_dex.abs().lt(.1)
save('emission_clock',w)
print(w[['both_oxygen','both_balmer','joint','agree']].sum(),w[w.agree].sort_values('z_Spec').tail(4))
pack('orbitClock',dict(sun=compact(solar,9),seq=compact(s.iloc[8:][['pl_name','pl_orbeccen']],9),gal=compact(g[['key','name','M_V','g1','g_half','r3_pc','mass_HI','subset','sigma_fraction','r_fraction','distance_host','metallicity']].assign(g1=g.g1*1e12,g_half=g.g_half*1e12),8),disk=compact(d[['name','idx','radius_kpc']].assign(x=np.log10(d.baryon_ms2),y=np.log10(d.observed_ms2)),5),light=compact(w[['Unique_ID','age_gyr','joint','agree']],5)))
