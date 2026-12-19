import pandas as pd,numpy as np,json,cv2 as cv
from pathlib import Path
from scipy.spatial.distance import cdist
from scipy.optimize import linear_sum_assignment
from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree
def save(k,d):d.to_csv('records/'+k+'.csv',index=False)
a=pd.read_csv('vista/dwarf_all.csv');a['key']=a.key.astype(str)
old=pd.read_csv('records/group.csv')
def basis(ra,dec):
 x,y=np.deg2rad([ra,dec])
 return np.array([[np.cos(y)*np.cos(x),np.cos(y)*np.sin(x),np.sin(y)],[-np.sin(x),np.cos(x),0],[-np.sin(y)*np.cos(x),-np.sin(y)*np.sin(x),np.cos(y)]])
center=old[old.name=='Andromeda'].iloc[0]
b=basis(center.ra,center.dec)
xyz=SkyCoord(a.ra,a.dec,unit='deg').cartesian.xyz.value.T
los,E,N=(xyz@b.T).T;theta=np.arccos(los.clip(-1,1))
a['theta']=np.rad2deg(theta)
for k,v in zip(['parallel','east','north'],[los,E,N]):a[k]=a.distance*v
a['tangent']=np.hypot(a.east,a.north)
# Locate the annotation rings independently of any dwarf distances
im=cv.imread('vista/m31.jpg');im=cv.cvtColor(im,cv.COLOR_BGR2HSV);yellow=cv.inRange(im,(17,125,158),(39,255,255))
r=cv.HoughCircles(yellow,cv.HOUGH_GRADIENT,1,24,param1=90,param2=14,minRadius=14,maxRadius=20)[0]
r=r[np.argsort(r[:,1])];frac=im.shape[1]/880
q=a[(a.theta<18)&(a.distance.between(300,1300))].copy()
names=['ngc_0185','ngc_0147','ngc_0205','m_032']
target=np.array([[427,216],[452,215],[437,374],[427,394]])*frac
ref=[np.argmin(np.linalg.norm(r[:,:2]-v,axis=1)) for v in target]
inds=[q.index.get_loc(a[a.key==k].index[0]) for k in names]
def fit(X,Y):
 x=X[:,0]+1j*X[:,1];y=Y[:,0]+1j*Y[:,1]
 k,t=np.linalg.lstsq(np.c_[x,np.ones(len(x))],y,rcond=None)[0]
 return np.array([[k.real,-k.imag,t.real],[k.imag,k.real,t.imag]])
def predict(A,U):return np.c_[A,np.ones(len(A))]@U.T
def match(A):
 U=fit(A[inds],r[ref,:2]);steps=[]
 for limit in [72,45,32,24,22,22]:
  dist=cdist(predict(A,U),r[:,:2]);i,j=linear_sum_assignment(dist)
  take=dist[i,j]<limit;i=i[take];j=j[take]
  if len(i)<4:break
  U=fit(A[i],r[j,:2]);steps.append(len(i))
 return U,cdist(predict(A,U),r[:,:2]),steps
results=[]
for mode,rad in {'TAN':np.tan(theta),'SIN':np.sin(theta),'ARC':theta,'STG':2*np.tan(theta/2),'ZEA':2*np.sin(theta/2)}.items():
 A=np.c_[-E,N*-1][q.index]*np.rad2deg(rad/np.sin(theta))[q.index,None];U,d,steps=match(A)
 ir,jr=linear_sum_assignment(d);res=d[ir,jr];print(mode,steps,np.round(np.percentile(res,[25,50,85,100]),2))
 results.append((np.median(res),mode,U,d,A))
_,mode,U,d,A=min(results,key=lambda m:m[0]);print(mode,U)
rr=[]
for i in range(len(r)):
 j=np.argmin(d[:,i]);x,y=r[i,:2];diff=d[j,i]
 rr.append([i,x,y,r[i,2],q.key.iloc[j],q.name.iloc[j],diff,np.sort(d[:,i])[1],q.theta.iloc[j]])
rec=pd.DataFrame(rr,columns='ring x y radius key name residual second theta'.split());print(rec.round(1).to_string(index=False))
print('unmatched',q[~q.key.isin(rec.key)].name.tolist())
# Test each assigned ring with that ring excluded from the fitted projection.
assert rec.key.is_unique and (rec.residual<rec.radius).all()
keep=[q.index.get_loc(a[a.key==k].index[0]) for k in rec.key]
picked=A[keep]
errors=[]
for j in range(len(rec)):
 use=np.arange(len(rec))!=j
 P=fit(picked[use],r[use,:2]);dd=cdist(predict(A,P),r[j:j+1,:2]).ravel()
 errors.append([dd[keep[j]],int(np.argmin(dd)==keep[j])])
rec[['loo_px','nearest']]=errors
save('andromeda_markers',rec)
print('loo',rec.loo_px.median(),rec.loo_px.max(),rec.nearest.sum())
# Candidate identity links to the earlier Local Group catalog by reciprocal direction within 5 arcmin.
s=SkyCoord(a.ra,a.dec,unit='deg');prev=SkyCoord(old.ra,old.dec,unit='deg')
j,dist,_=s.match_to_catalog_sky(prev);reverse=prev.match_to_catalog_sky(s)[0]
a['old_name']=old.name.values[j];a['match_arcsec']=dist.arcsec
a.loc[(dist.arcmin>5)|(reverse[j]!=np.arange(len(a))),['old_name','match_arcsec']]=[None,np.nan]
a['d']=a.distance;a['l']=a.ll;a['b']=a.bb
a['anchor']=a.ref_distance.str.startswith('Savino2022',na=False)&(a.host=='m_031')
a['depth']=776.247-a.parallel;a['r31']=np.hypot(a.tangent,a.depth)
a=a.merge(rec[['key','x','y','ring','loo_px']],how='left',on='key',validate='1:1')
print('matches',a.old_name.count(),len(a),a.confirmed_galaxy.sum(),a[['l','b','name','ra','dec','distance']].isna().sum())
print(a[a.epoch.notna()] if 'epoch' in a else a[a.old_name.notna()][['name','old_name']].tail(14))
u=a[a.anchor].copy()
assert len(u)==32
R=np.random.default_rng(311226)
Ndraw=40000
def simulations(shared):
 hm=R.normal(0,shared,(Ndraw,1))
 dm=24.45+hm+np.sqrt(.06**2-shared**2)*R.normal(size=(Ndraw,1))
 h=10**(dm/5-2)
 e=(u.distance_modulus_em.values+u.distance_modulus_ep.values)/2
 m=u.distance_modulus.values+hm+np.sqrt(e**2-shared**2)*R.normal(size=(Ndraw,len(u)))
 s=10**(m/5-2);z=h-s*np.cos(np.deg2rad(u.theta.values))
 take=(z>0).sum(1)
 print('depth model',shared, (u.depth>0).sum(),take.mean(),np.quantile(take,[.05,.5,.95]),(take>len(u)/2).mean())
 a.loc[u.index,'side_prob_'+str(int(shared*100))]=(z>0).mean(0)
 return pd.DataFrame(dict(n=np.arange(len(u)+1),draws=np.bincount(take,minlength=len(u)+1),shared_sigma_mag=shared))
hist=pd.concat([simulations(0),simulations(.04)])
save('andromeda_trials',hist)
from itertools import combinations
pairs=[]
for i,j in combinations(u.index,2):
 angle=s[i].separation(s[j]).radian
 m,n=a.loc[i],a.loc[j]
 proj=2*np.sin(angle/2)*np.sqrt(m.d*n.d)
 ds=R.normal(size=(10000,2))*np.array([(m.distance_em+m.distance_ep)/2,(n.distance_em+n.distance_ep)/2])+[m.d,n.d]
 delta=np.hypot(ds[:,0]-ds[:,1],2*np.sin(angle/2)*np.sqrt(ds[:,0]*ds[:,1]))
 pairs.append([m.key,n.key,np.rad2deg(angle),proj,abs(m.d-n.d),np.hypot(m.d-n.d,proj),*np.percentile(delta,[5,50,95]),abs(m.vlos_systemic-n.vlos_systemic)])
pairs=pd.DataFrame(pairs,columns='key1 key2 angle_deg transverse_kpc depth_kpc separation_kpc p05_kpc p50_kpc p95_kpc delta_vlos'.split())
print(pairs.sort_values('angle_deg').head(5).round(1).to_string(index=False))
print(pairs.loc[pairs.key1=='ngc_0147'].round(2))
save('m31_pairs',pairs)
save('lvdb',a)
from base64 import b64encode
cols='key name host confirmed_galaxy ra dec d l b distance_em distance_ep old_name metallicity metallicity_type vlos_systemic M_V east north parallel r31 depth x y loo_px side_prob_0 side_prob_4 anchor'.split()
assert all(a[k].notna().all() for k in ['d','ra','dec','l','b','name'])
Path('assets/dwarfs').write_text(a[cols].to_json(orient='split',index=False,double_precision=6))
Path('assets/m31').write_text(json.dumps(dict(img='data:image/jpeg;base64,'+b64encode(Path('vista/m31.jpg').read_bytes()).decode(),hist=hist.to_dict('records'),pairs=json.loads(pairs.round(4).to_json(orient='records'))),separators=(',',':')))
# Post-selection diagnostic, two extremes among the 12 pairs below two degrees.
close=pairs[pairs.angle_deg<2].sort_values('separation_kpc')
a4=close.iloc[[0,-1]]
d4=u.set_index('key').loc[a4[['key1','key2']].values.ravel()]
err=(d4.distance_modulus_em.values+d4.distance_modulus_ep.values)/2
rows=[]
for shared in [0,.04]:
 rg=np.random.default_rng(13779)
 dm=d4.distance_modulus.values+rg.standard_normal((100000,4))*np.sqrt(err**2-shared**2)+rg.standard_normal((100000,1))*shared
 dist=10**(dm/5-2)
 transverse=2*np.sqrt(dist[:,::2]*dist[:,1::2])*np.sin(np.deg2rad(a4.angle_deg.values/2))
 sep=np.hypot(transverse,dist[:,::2]-dist[:,1::2])
 ratio=sep[:,1]/sep[:,0]
 rows.append([shared,100000,*np.percentile(ratio,[5,50,95]),(ratio>1).mean(),(ratio>3).mean(),(abs(transverse[:,1]/transverse[:,0]-1)<.05).mean()])
contrast=pd.DataFrame(rows,columns=['common_sigma_mag','draws','ratio_p05','ratio_p50','ratio_p95','p_above_1','p_above_3','transverse_within_5pct'])
print(contrast.to_string(index=False));save('pair_contrast',contrast)
