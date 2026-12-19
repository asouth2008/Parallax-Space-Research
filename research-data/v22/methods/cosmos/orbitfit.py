import numpy as np,pandas as pd,json
from pathlib import Path
from scipy.optimize import least_squares
D=41.2441
def save(name,d):
 d.to_csv('records/'+name+'.csv',index=False)
p=pd.read_csv('records/hr_positions.csv')
stars='bcde'
more=pd.DataFrame([['2023-08-03','NIRISS',i,x,y,sx,sy,mag,err] for i,x,y,sx,sy,mag,err in zip('bcdef',[1645.2,-291.6,-634.4,-225.8,-15.0],[535.7,917.7,-321.1,302.2,149.0],[32.9,15.2,14.,10.4,19.3],[28.7,16.2,18.,13.3,22.8],[8.97,9.57,8.91,8.66,9.14],[.21,.36,.18,.23,.39])]+[['2018-08-28','GRAVITY','e',-357.64,163.34,.07,.18,None,None]],columns='date telescope planet east_mas north_mas se_mas sn_mas F380M_contrast_mag mag_error'.split())
more['status']=np.where(more.planet=='f','candidate','established');save('hr_extra',more)
for col,old in zip(['east','north','sigma_e','sigma_n'],['east_mas','north_mas','se_mas','sn_mas']):more[col]=more[old]/1000
p=pd.concat([p,more[more.status=='established'].assign(train=False)],ignore_index=True)
j=np.array([stars.index(i) for i in p.planet]);t=(pd.to_datetime(p.date)-pd.Timestamp('2010-01-01')).dt.days.to_numpy()/365.25
z=(p.east+1j*p.north).values*1000;se=p.sigma_e.fillna(p.sigma_radial_adopted).values*1000;sn=p.sigma_n.fillna(p.sigma_radial_adopted).values*1000
def state(v,j,t,M):
 inc,node=v[:2];a=v[2:6][j];L=v[6:10][j]-2*np.pi*t*np.sqrt(M/a**3)
 h,k=(v[10:14][j],v[14:18][j]) if len(v)>10 else (0.,0.)
 F=L
 for _ in range(5):F=F-(F-k*np.sin(F)+h*np.cos(F)-L)/(1-k*np.cos(F)-h*np.sin(F))
 beta=1/(1+np.sqrt(1-h*h-k*k));x=a*((1-beta*h*h)*np.cos(F)+beta*h*k*np.sin(F)-k)
 y=a*((1-beta*k*k)*np.sin(F)+beta*h*k*np.cos(F)-h)
 return (x+1j*y*np.cos(inc))*np.exp(1j*node)*1000/D,y*np.sin(inc)
def solve(mask,ecc,M=1.5,seed=None):
 def residual(v):
  u=state(v,j[mask],t[mask],M)[0]-z[mask]
  return np.r_[u.real/se[mask],u.imag/sn[mask],v[10:]/.1]
 lo=np.r_[.0,-8,[40,22,13,9],[-20]*4,[-.45]*(8*ecc)];hi=np.r_[1.35,8,[110,65,44,32],[20]*4,[.45]*(8*ecc)]
 initial=np.array([np.angle(z[mask&(j==i)][np.argmin(abs(t[mask&(j==i)]))]) for i in range(4)])
 guesses=[np.r_[.45,q,[71,40,26,16],initial-q,[0.]*(8*ecc)] for q in np.arange(4)*np.pi/4] if seed is None else [seed]
 r=min([least_squares(residual,x,bounds=(lo,hi),max_nfev=400,ftol=1e-9) for x in guesses],key=lambda a:a.cost)
 return r.x,r.cost
if __name__=='__main__':
 pars=[];out=[];sens=[];assets={};idx=np.where(t>=8)[0]
 for mode in ['circle','ellipses','early']:
  m=p.train.values.astype(bool)|((mode=='early')&(p.telescope=='Hubble').values)
  ecc=mode!='circle';v,c=solve(m,ecc)
  pred=state(v,j,t,1.5)[0]
  print(mode,m.sum(),np.round(v[:6],3),round(c,2),np.round(abs(pred[idx]-z[idx]),2),flush=True)
  for i,k in enumerate(stars):
   pars.append([mode,k,m.sum(),v[0],v[1],v[2+i],v[6+i],v[10+i] if ecc else 0,v[14+i] if ecc else 0,c])
  for i in idx:out.append([mode,p.date[i],p.telescope[i],p.planet[i],pred[i].real,pred[i].imag,z[i].real,z[i].imag,abs(pred[i]-z[i])])
  assets[mode]=dict(v=v.tolist(),n=int(m.sum()))
  for omit in ['mass1.4','mass1.6']+sorted(set(p.date[m])):
   mask=m&(p.date!=omit).values
   M=float(omit[4:]) if omit.startswith('mass') else 1.5
   w,_=solve(mask,ecc,M,v)
   u=state(w,j,t,M)[0]
   for i in idx:sens.append([mode,omit,p.telescope[i],p.planet[i],u[i].real,u[i].imag,abs(u[i]-z[i])])
 save('hr_elements',pd.DataFrame(pars,columns='model planet measurements tilt_rad node_from_east_rad axis_AU mean_longitude_2010_rad e_sin_peri e_cos_peri half_penalized_chi2'.split()))
 b=pd.DataFrame(out,columns='model date telescope planet predicted_e_mas predicted_n_mas observed_e_mas observed_n_mas miss_mas'.split());save('hr_scores',b)
 r=pd.DataFrame(sens,columns='model perturbation telescope planet east_mas north_mas miss_mas'.split());save('hr_sensitivity',r)
 for k in assets:
  s=r[(r.model==k)&~r.perturbation.str.startswith('mass')&(r.telescope=='Webb')]
  assets[k]['span']=s.groupby('planet').miss_mas.agg(['min','max']).round(3).values.tolist()
 assets['scores']=b.to_dict('records');assets['positions']=p[['telescope','date','planet','east','north','train']].to_dict('records')
 Path('assets/orbits').write_text(json.dumps(assets))
