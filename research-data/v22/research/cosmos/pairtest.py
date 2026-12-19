import pandas as pd,numpy as np
from ray import cos,c,u,zL
A=((1+zL)*cos.angular_diameter_distance(zL)/c).to_value(u.day)*u.arcsec.to(u.rad)**2
r=pd.read_csv('lens/rays.csv',dtype={'image':str}).set_index('image')
s=pd.read_csv('lens/systems.csv').set_index('family')
t=pd.read_csv('lens/time_checks.csv',dtype={'i':str,'j':str})
for suf,field in [('41','dt41_days'),('G','dtG_days'),('4','dt4_days_integral')]:
 def test(row):
  sub=r.loc[[row.i,row.j]];b=['beta'+suf+v for v in 'xy']
  shift=sub[b].mean().values-r[r.family==row.family][b].mean().values
  dp=np.diff(sub[['x','y']].values,axis=0)[0]
  return row[field]-A*dp.dot(shift)/s.loc[row.family,'factor']
 t['two_image_'+suf+'_days']=t.apply(test,axis=1)
t.to_csv('lens/pair_test.csv',index=False)
print(t[t.dt41_days*t.dtG_days<0].iloc[:,[1,2,3,9,-3,-2,-1]].round(4))
print('two-image disagreements',sum(t.two_image_41_days*t.two_image_G_days<0))
