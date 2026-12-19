from long import *
i=11089
p=ts[5];dd=np.linalg.norm(xy(p)-xy(p)[i],axis=1)
g=ok.all(1)
for k in ['psf_flux','aper02_flux','aper04_flux','aper08_flux','aper16_flux','kron_flux']:
 v=get(k)
 med=np.median(v[:,5:],axis=1)/np.median(v[:,:5],axis=1)
 print(k,'target',round(med[i],2))
 for d in [30,250]:
  q=(dd>1)&(dd<d)&g&(v[:,5]>v[i,5]/3)&(v[:,5]<v[i,5]*3)&(med>0)
  if q.sum():print(d,q.sum(),np.round(np.percentile(med[q],[5,50,95,100]),2))
print('nearest')
for j in np.argsort(dd)[:10]:print(j,round(dd[j],2),np.round(get('aper04_flux')[j,[0,2,4,5,8,12]]/1000,1))
for f in sorted(glob.glob('data/r01054*.parquet')):
 if 'f146' in f:continue
 z=read(f);d=np.linalg.norm(xy(z)-xy(p)[i],axis=1);j=d.argmin();print(f[15:29],f[-16:-12],round(d[j],2),round(z['kron_abmag'][j],2),z['warning_flags'][j])
