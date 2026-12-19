import pandas as pd,numpy as np
rng=np.random.default_rng(149)
a=pd.read_csv('records/disc.csv')
R=np.pi/180;u=a.d*np.cos(a.b*R)
a['sun_x']=u*np.cos(a.l*R);a['sun_y']=u*np.sin(a.l*R);a['sun_z']=a.d*np.sin(a.b*R)
a['gal_r']=np.hypot(a.sun_x-8.2,a.sun_y)
rows=[]
for lo,hi in [(6,10),(10,13),(13,18),(18,23)]:
 for s in [-1,1]:
  for cut in [.2,.1]:
   q=a[(a.sun_y*s>0)&(a.gal_r>=lo)&(a.gal_r<hi)&(a.err/a.d<cut)&a.period.notna()]
   z=q.sun_z.values
   if not len(z):continue
   boot=np.median(rng.choice(z,(2000,len(z))),axis=1)
   rows.append([lo,hi,s,cut,len(q),np.median(z),*np.percentile(boot,[2.5,97.5])])
d=pd.DataFrame(rows,columns='Rlow_kpc Rhigh_kpc Ysign max_fractional_error n median_Z_kpc bootstrap025 bootstrap975'.split());print(d.round(3).to_string(index=False));d.to_csv('records/disk_test.csv',index=False)
a.to_csv('records/galactic.csv',index=False)
