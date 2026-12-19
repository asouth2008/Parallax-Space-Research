from fieldlight11 import *
from astropy.constants import G,c
from astropy import units as u
from scipy.optimize import minimize_scalar
from astropy.coordinates import search_around_sky
pts=SkyCoord(q.w_ra,q.w_dec,unit='deg')
I,J,A,_=search_around_sky(pts,pts,6*u.arcsec)
rows=[]
for i,j,a in zip(I,J,A):
 l=q.iloc[i];s=q.iloc[j]
 if l.z>=s.z:continue
 dl=cos.angular_diameter_distance(l.z);ds=cos.angular_diameter_distance(s.z);dls=cos.angular_diameter_distance_z1z2(l.z,s.z)
 theta=a.radian
 ref=(c*c/(4*G)*dl*ds/dls*theta**2).to_value(u.Msun)
 rows.append(dict(front=l['name'],back=s['name'],i=int(i),j=int(j),angle=a.arcsec,zl=l.z,zs=s.z,dl_mpc=dl.value,ds_mpc=ds.value,dls_mpc=dls.value,plane_kpc=theta*dl.value*1000,delta_gyr=s.time-l.time,trial_msun=ref,pa=pts[i].position_angle(pts[j]).deg))
pairs=pd.DataFrame(rows).sort_values('angle')
save('sight_pairs',pairs)
print(pairs.query('angle<2')[['front','back','angle','plane_kpc','delta_gyr','trial_msun']].to_string(index=False))
print(len(pairs),pairs.query("angle<2 & delta_gyr>1").shape)
z=np.arange(0.0,16.001,.02)
chart=pd.DataFrame(dict(z=z,kpc_as=cos.kpc_proper_per_arcmin(z).value/60,age_gyr=cos.age(z).value))
save('angular_scale',chart)
peak=minimize_scalar(lambda a:-cos.kpc_proper_per_arcmin(a).value/60,bounds=(0,16),method='bounded')
print(peak.x,-peak.fun)
pack('rulerData',dict(peak=[peak.x,-peak.fun],chart=compact(chart,7),pairs=compact(pairs,8)))
