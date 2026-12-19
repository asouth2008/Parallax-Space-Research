from parstars import *
def sub(n):return pd.read_csv('par/dr'+str(n)+'subset.csv',dtype={'source_id':str})
df=sub(3).merge(sub(4),on='source_id',how='left',suffixes=('_3','_4')).merge(a[['id','source_id','min_pc','approach_yr']],on='source_id')
dt=df.ref_epoch_4-df.ref_epoch_3
df['sep_mas']=SkyCoord(df.ra_3+df.pmra_3*dt/3.6e6/np.cos(np.radians(df.dec_3)),df.dec_3+df.pmdec_3*dt/3.6e6,unit='deg').separation(SkyCoord(df.ra_4,df.dec_4,unit='deg')).mas
df['use_4']=(df.sep_mas<100)&(df.ruwe_4<1.4)&(df.radial_velocity_error_4<=3)&(df.parallax_4>0)&df.radial_velocity_4.notna()
def closest(p,x,y,v):
 d=1000/p;w=4.74047046*np.hypot(x,y)/p
 return d*w/np.hypot(v,w),-d*v/(v**2+w**2)/1.022712165e-6
for j in ['3','4']:
 df['pc_'+j],df['yr_'+j]=closest(*[df[k+'_'+j] for k in ['parallax','pmra','pmdec','radial_velocity']])
df.loc[~df.use_4,['pc_4','yr_4']]=np.nan
rng=np.random.default_rng(662)
for i,r in df.iterrows():
 if not np.isfinite(r.pc_3):continue
 q=closest(*[rng.normal(r[k+'_3'],r[k+'_error'+('_3' if k in ['parallax','radial_velocity'] else '')],20000) for k in ['parallax','pmra','pmdec','radial_velocity']])
 for key,v in zip(['pc','yr'],q):
  for z in [16,50,84]:df.loc[i,'dr3_'+key+str(z)]=np.percentile(v,z)
save('encounter_check',df)
print(df[['id','sep_mas','pc_3','yr_3','pc_4','yr_4','dr3_pc16','dr3_pc84']].round(5).to_string(index=False))
