from glob12 import *
def transform(a):
 co=SkyCoord(ra=a.ra.values*u.deg,dec=a.dec.values*u.deg,distance=a.d.values*u.kpc,pm_ra_cosdec=a.pmra.values*u.mas/u.yr,pm_dec=a.pmdec.values*u.mas/u.yr,radial_velocity=a.rv.values*u.km/u.s).galactic
 return co.cartesian.xyz.to_value(u.kpc).T*[-1,1,1],co.velocity.d_xyz.to_value(u.km/u.s).T*[-1,1,1]
a=pd.read_csv(R/'halo_objects.csv')
q,v=transform(a);offset=a[['U','V','W']].values-v
audit=a[['key']].copy()
audit[['u0','v0','w0']]=offset
audit['residual_kms']=np.linalg.norm(offset-np.median(offset,axis=0),axis=1)
save('halo_frame',audit)
print(audit.describe(),flush=True)
for obj in ['ngc6341','ngc0104','ngc5139','pal5']:
 t=a[a.key==obj].iloc[0];n=256;rng=np.random.default_rng(6341);f=pd.DataFrame([t.to_dict()]*n)
 P,V=transform(f);noise=rng.normal(size=(4,n))
 noise[3]=noise[2]*t.rho+np.sqrt(1-t.rho**2)*noise[3]
 for i,k in enumerate(['d','rv','pmra','pmdec']):f[k]+=noise[i]*t[k+'_err']
 p,v=transform(f)
 f[['X','Y','Z']]+=p-P;f[['U','V','W']]+=v-V
 table,_,_=evolve(f,.05)
 table['run']=np.tile(np.arange(n),3)
 if obj=='ngc6341':allrows=[]
 allrows.append(table)
q=pd.concat(allrows);print(q.groupby(['key','halo']).drift.max())
r=q.groupby(['key','halo'])[['rmin','rmax','prev','next']].quantile([.16,.5,.84]).reset_index().rename(columns={'level_2':'quantile'})
print(r.round(3).to_string(index=False))
save('halo_samples',r);pack('haloTrials',compact(r,6))
