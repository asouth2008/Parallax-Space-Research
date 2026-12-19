from skynodes import *
def read(n):return pd.read_csv(R/(n+'.csv'))
G=6.67430e-11;pc=3.085677581491367e16
s=read('satellites');s=s[s.primary_epoch.eq(1)&s.radius_km.gt(0)].copy()
s['gm_planet']=s.planet.map(read('jpl_physics').set_index('planet').mass_e24)*1e24*G
s=s[s.gm_planet.gt(0)&s.a_km.gt(0)&s.ecc.ge(0)&s.ecc.lt(1)]
s['gradient_ms2']=2*s.gm_planet*(s.radius_km*1000)/(s.a_km*1000)**3
s['peri_apo_ratio']=((1+s.ecc)/(1-s.ecc))**3
s['fraction_self']=s.gradient_ms2/s.surface_mps2.where(s.surface_mps2>0)
s=s[['planet','moon','code','radius_km','a_km','ecc','gradient_ms2','peri_apo_ratio','fraction_self']]
save('moon_tide',s)
v=read('jpl_vectors').merge(s,on='code')
v['separation_km']=np.linalg.norm(v[['x','y','z']],axis=1)
v['instant_ms2']=v.gradient_ms2*(v.a_km/v.separation_km)**3
save('tidal_series',v[['code','jd_tdb','separation_km','instant_ms2']])
a=read('lvdb');a=a[a.confirmed_galaxy.eq(1)&a.vlos_sigma.gt(0)&a.rhalf_sph_physical.gt(0)].copy()
a['r3_pc']=4/3*a.rhalf_sph_physical
a['mhalf_solar']=4*a.vlos_sigma**2*a.rhalf_sph_physical/4.30091727e-3
a['dex_diff']=np.log10(a.mhalf_solar)-a.mass_dynamical_wolf
a['g_half']=3*(a.vlos_sigma*1000)**2/(pc*a.r3_pc)
a['cross_myr']=a.r3_pc*pc/(a.vlos_sigma*1000)/31557600e6
a['mass_light']=2*a.mhalf_solar/(10**(-.4*(a.M_V-4.83)))
for b,e,k in [('lo','em',-1),('hi','ep',1)]:
 w=a.vlos_sigma+k*a['vlos_sigma_'+e];z=a.rhalf_sph_physical+k*a['rhalf_sph_physical_'+e]
 a['mass_'+b]=4*w.where(w.gt(0))**2*z.where(z.gt(0))/4.30091727e-3
a=a[['key','name','vlos_sigma','r3_pc','mhalf_solar','dex_diff','g_half','cross_myr','mass_light','mass_lo','mass_hi']]
save('dispersion_gravity',a)
b=read('track_controls').merge(read('field_motion')[['label','source_id','F150W_compact','F277W_compact']],on='label')
b=b[~b.label.isin([111,221])&b.F150W_compact.gt(.68)&b.F277W_compact.gt(.54)]
save('compact_controls',b)
print(len(s),len(v),len(a),a.dex_diff.abs().median());print(b.groupby('frame').ratio.describe())
print(s[s.code.isin([501,502,602,606])].to_string(index=False))
pack('gravityPath',dict(moons=compact(s,15),dwarfs=compact(a,15),vectors={str(n):d.instant_ms2.to_numpy().tolist() for n,d in v.groupby('code')}))
