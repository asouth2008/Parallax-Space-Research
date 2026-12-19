from skynodes import *
q=pd.read_csv(R/'planets.csv')
a=q.pl_orbsmax.where((q.pl_orbsmax>0)&q.pl_orbsmaxlim.eq(0))
e=q.pl_orbeccen.where(q.pl_orbeccenlim.eq(0)&q.pl_orbeccen.ge(0)&q.pl_orbeccen.lt(1))
u=q[['pl_name','hostname']].copy()
u['flux_a']=10**q.st_lum/a**2
u['flux_peri']=u.flux_a/(1-e)**2;u['flux_apo']=u.flux_a/(1+e)**2
u['flux_time_mean']=u.flux_a/np.sqrt(1-e**2)
u['a_star_ms2']=1.3271244e20*q.st_mass/(149597870700*a)**2
u['blackbody_a_K']=278.33*u.flux_a**.25
u['light_min_a']=a*499.004784/60
u['ratio_archive']=u.flux_a/q.pl_insol.where(q.pl_insol>0)
print(u.count(),u.ratio_archive.median());print(u[u.pl_name=='Proxima Cen b'])
save('planet_light',u)
pack('planetLight',compact(u.drop(columns=['hostname']),9))
r=pd.read_csv(R/'rotation.csv')
r=r[r.usable&r.baryon_ms2.gt(0)&r.observed_ms2.gt(0)].copy()
r['empirical_ms2']=r.baryon_ms2/(-np.expm1(-np.sqrt(r.baryon_ms2/1.2e-10)))
r['residual_dex']=np.log10(r.observed_ms2/r.empirical_ms2)
r['orbital_myr']=2*np.pi*r.radius_kpc*3.08567758e16/r.speed_kms/31557600/1e6
r['spherical_mass_msun']=r.radius_kpc*r.speed_kms**2/4.30091727e-6
print(len(r),r.name.nunique(),r.residual_dex.median(),r.residual_dex.abs().median())
save('rotation_inference',r[['name','idx','empirical_ms2','residual_dex','orbital_myr','spherical_mass_msun']])
j=pd.read_csv(R/'JADES.csv')
p=j[j.z_Spec_flag.isin(list('ABC'))&j.z_Spec.gt(0)][['Unique_ID','z_Spec']].copy().set_index('Unique_ID')
p['kpc_arcsec']=cos.kpc_proper_per_arcmin(p.z_Spec.values).value/60
DL=cos.luminosity_distance(p.z_Spec.values).to('cm').value
for k in ['3','5']:
 h=pd.read_parquet(R/('R1000_'+k+'pix.parquet')).set_index('Unique_ID').loc[p.index]
 def line(key):
  flux=h[key+'_flux'];err=h[key+'_flux_err']
  return flux.where(err.gt(0)&(flux>=5*err))
 A=line('HBaA_6563');B=line('HBaB_4861');O=line('O3_5007')
 p['balmer'+k]=A/B;p['oxygen'+k]=O/B;p['sulfur'+k]=line('S2_6718')/line('S2_6732')
 p['nitrogen'+k]=line('N2_6584')/A
 p['log_Lha'+k]=np.log10(4*np.pi*DL**2*A*1e-20)
for f in ['balmer','oxygen','sulfur','nitrogen']:
 p[f+'_dex']=np.log10(p[f+'5']/p[f+'3'])
print(p.count(),p.balmer5[p.balmer3.notna()].median(),p.balmer_dex.abs().median())
save('nebular_lines',p.reset_index())
pack('nebulae',compact(p.dropna(subset=['log_Lha5','oxygen5','sulfur5'],how='all').reset_index(),6))
