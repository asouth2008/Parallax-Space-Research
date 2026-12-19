from spikes import *
from hg import g
import re
ids={4001:4000,4625:4626,5217:5218,1119:1121,89:90,4633:4634,954:955,990:991,1624:1625,4176:4177,4201:4202,1053:1052,2197:2198,1723:1724,294:295,2241:2242,3474:3475,5800:5801}
def source(t):
 q=pd.read_csv('pair/'+t+'.csv',dtype={'source_id':str}).merge(near.reset_index()[['id','source_id','rv_flag','ra','dec','pmRA','pmDec']],on='source_id',suffixes=('','_cns'))
 q['sep_cns']=SkyCoord(q.ra_cns+q.pmRA*1.5/3.6e6/np.cos(np.radians(q.dec_cns)),q.dec_cns+q.pmDec*1.5/3.6e6,unit='deg').separation(SkyCoord(q.ra,q.dec,unit='deg')).mas
 return q
dr=source('gaia4');dr=dr[dr.sep_cns<100].set_index('id')
ac=source('acceleration_astro');ac=ac[ac.sep_cns<100].set_index('id')
def offset(a,c):
 return np.array([x.arcsec for x in SkyCoord(a.ra,a.dec,unit='deg').spherical_offsets_to(SkyCoord(c.ra,c.dec,unit='deg'))])
def delta(x,y):return np.degrees(np.arccos(np.clip(np.dot(x,y)/np.linalg.norm(x)/np.linalg.norm(y),-1,1)))
def compact(d,n=6):return json.loads(d.to_json(orient='records',double_precision=n))
def solve():
 sol=source('two_body_orbit');sol['linked']=sol.id.isin(dr.index)&(sol.sep_cns.isna()|(sol.sep_cns<100))
 K=sol.semi_amplitude_primary
 center=sol.center_of_mass_velocity+K*sol.eccentricity*np.cos(np.radians(sol.arg_periastron))
 sol['low_kms']=center-K;sol['high_kms']=center+K
 sol['massfn_solar']=1.036149e-7*sol.period*K**3*(1-sol.eccentricity**2)**1.5
 sol=sol[['center_of_mass_velocity','semi_amplitude_primary','arg_periastron','low_kms','high_kms','massfn_solar','id','source_id','solution_type','period','period_error','eccentricity','gof','flags','sep_cns','linked']]
 save('rv_orbits',sol)
 f=near[near.rv_flag].reset_index()[['id','source_id','rv0','radial_velocity','rv_difference','ruwe','accepted']].copy()
 for key in ['radial_velocity','radial_velocity_error','sep_cns']:f['dr4_'+key]=f.id.map(dr[key])
 f['nfits']=f.id.map(sol[sol.linked].groupby('id').size()).fillna(0).astype(int)
 f['hg_chi2']=f.id.map(g.set_index('id').chi2)
 for q in sol[sol.linked&sol.low_kms.notna()].itertuples():
  if q.id not in f.id.values:continue
  k=f.id==q.id;r=near.loc[q.id]
  f.loc[k,'both_inside']=int(q.low_kms<=r.rv0<=q.high_kms and q.low_kms<=r.radial_velocity<=q.high_kms)
  f.loc[k,'delta_pc_10k']=abs(q.center_of_mass_velocity-r.rv0)*1.022712165e-6*1e4
  f.loc[k,'system_rv']=q.center_of_mass_velocity
 save('rv_checks',f)
 print(f[['id','rv_difference','dr4_radial_velocity','nfits','hg_chi2']].to_string(index=False))
 return f,sol
def build():
 checks=[];ang=[];keep=[];ephem=Path('pair/ephem').read_text(encoding='latin1').splitlines()
 for i,j in ids.items():
  a=near.loc[i];c=near.loc[j];o=b[b.id==i].sort_values('a',ascending=False).iloc[0];xy=offset(a,c);m=state(o,Time(2016.,format='jyear').byear)
  flip=1 if xy@m[:2]>0 else -1
  rec=o.to_dict();rec.update(dict(comp=j,name='61 Cygni' if i==5217 else 'GJ '+a.gj,flip=flip,east=xy[0],north=xy[1],rho=np.linalg.norm(xy),pmE=c.pmRA-a.pmRA,pmN=c.pmDec-a.pmDec,off16=np.linalg.norm(xy-flip*m[:2]),rho_au=np.linalg.norm(xy)*a.d,depth_au=abs(m[2])*a.d))
  if i in dr.index and j in dr.index:
   xy4=offset(dr.loc[i],dr.loc[j]);rec.update(east4=xy4[0],north4=xy4[1],off17=np.linalg.norm(xy4-flip*state(o,Time(2017.5,format='jyear').byear)[:2]))
  line=next(v for v in ephem if v.startswith(o.wds) and o.ref in v and o.label in v)
  ref=np.array(list(map(float,line.split(o.ref)[-1].split()[:10]))).reshape(5,2)
  for year,(pa,rho) in enumerate(ref,2025):
   pre=state(o,year)[:2];pt=pa*np.pi/180
   checks.append(dict(id=i,year=year,rho=rho,pa=pa,model_sep=np.linalg.norm(pre),model_pa=np.degrees(np.arctan2(*pre))%360,delta=np.linalg.norm(pre-rho*np.array([np.sin(pt),np.cos(pt)]))))
  for aa,bb in [(i,j),(j,i)]:
   t=offset(near.loc[aa],near.loc[bb]);r=dict(id=aa,other=bb,system=i)
   if aa in g.id.values:
    z=g[g.id==aa].iloc[0];r.update(hgE=z.east,hgN=z.north,hgangle=delta(t,[z.east,z.north]),chi2=z.chi2)
   if aa in ac.index and bb in dr.index:
    z=ac.loc[aa];t=offset(dr.loc[aa],dr.loc[bb]);vec=np.array([z.acceleration_ra,z.acceleration_dec])
    r.update(d4E=vec[0],d4N=vec[1],angle4=delta(t,vec),d4norm=np.linalg.norm(vec),errE=z.acceleration_ra_error,errN=z.acceleration_dec_error,gof=z.gof,flags=int(z['flags']),sep_mas=z.sep_cns)
   ang.append(r)
  keep.append(rec)
 q=pd.DataFrame(keep);ang=pd.DataFrame(ang);checks=pd.DataFrame(checks)
 save('pair_orbits',q);save('pair_directions',ang);save('pair_ephemeris',checks)
 print(q[['id','label','flip','off16','off17','rho_au','depth_au']].round(2).to_string(index=False))
 print(ang.dropna(subset=['angle4'])[['id','angle4','hgangle','flags']].round(2).to_string(index=False));print(checks.delta.max(),abs(checks.rho-checks.model_sep).max())
 f,sol=solve()
 pack('binary',dict(orbits=compact(q,10),directions=compact(ang),rv=compact(f.drop(columns='source_id')),fits=compact(sol.drop(columns='source_id')),hg=compact(g[['id','HIP','chi2','east','north','speed_ms','accel_msyr']])))
if __name__=='__main__':build()
