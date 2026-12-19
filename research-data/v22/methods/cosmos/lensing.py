from ray import *
from itertools import combinations
import base64
from astropy.cosmology import Planck18
import cv2 as cv
k=sample('cats','kappa',ra,dec);g=sample('cats','gamma',ra,dec)
psi=sample('extra','psi',ra,dec)
B={team:np.c_[sample(team,'x-arcsec-deflect',ra,dec),sample(team,'y-arcsec-deflect',ra,dec)] for team in ['cats','extra']}
f2=factor(2)
mucheck=np.abs(1/((1-f2*k)**2-(f2*g)**2)/sample('cats','z02-magnif',ra,dec))
print('median abs fractional mu disagreement',np.median(abs(mucheck-1)))
D=cos.angular_diameter_distance(zL)
A=((1+zL)*D/c).to_value(u.day)*u.arcsec.to(u.rad)**2
print(D,A)
S=[];R=[];G={};V=[]
def enc(b):return 'data:image/jpeg;base64,'+base64.b64encode(b).decode()
def integral(team):
 ar=[fits.getdata(fil(team,key+'-arcsec-deflect')).astype(np.float64) for key in 'xy']
 def field(P):
  pix=P/(abs(h['CDELT1'])*3600)+w.wcs.crpix-1
  return np.stack([map_coordinates(a,[pix[:,1],pix[:,0]],order=1) for a in ar],axis=1)
 def integrate(x,y):
  steps=np.linspace(0,1,1001);f=field(x+steps[:,None]*(y-x))
  return np.trapezoid(f@(y-x),steps)
 return integrate
i4=integral('cats');i41=integral('extra')
for fam,a in d.groupby('family'):
 t=a[a.zspec>zL]
 if len(t)<2:continue
 j=t.index;z=t.zspec.median();f=factor(z)
 P=p[j];sp=[P-f*B[k][j] for k in B];bs=[x.mean(0) for x in sp]
 n=len(j);mu=1/((1-f*k[j])**2-(f*g[j])**2)
 def ge(b):return .5*np.sum((P-b)**2,1)
 ph=ge(bs[1])-f*psi[j];paths=np.array([i4(P[0],x) for x in P]);ph4=ge(bs[0])-f*paths
 times=(ph-ph.min())*(A/f);time4=(ph4-ph4.min())*(A/f)
 maxsep=max(np.linalg.norm(x-y) for x,y in combinations(P,2))
 tab=dict(family=int(fam),spec_images=n,catalog_images=len(a),z=z,factor=f,sky_max_arcsec=maxsep,image_rms=rms(P),CATS4_rms=rms(sp[0]),CATS41_rms=rms(sp[1]),days41=max(times),days4_integral=max(time4),age_Gyr=Planck18.lookback_time(z).value)
 S.append(tab)
 for u1,u2 in combinations(range(n),2):
  def diff(b):return (ge(b)[u2]-ge(b)[u1]-f*(psi[j[u2]]-psi[j[u1]]))*A/f
  test=[diff(b) for b in sp[1]]
  V.append([fam,t.MUL.iloc[u1],t.MUL.iloc[u2],times[u2]-times[u1],time4[u2]-time4[u1],min(test),max(test),i41(P[u1],P[u2])-(psi[j[u2]]-psi[j[u1]]),i4(P[u1],P[u2])-(paths[u2]-paths[u1])])
 rows=[]
 for l,idx in enumerate(j):
  u0=t.iloc[l]
  vals=dict(family=int(fam),image=u0.MUL,ra=u0.RAJ2000,dec=u0.DEJ2000,z=z,x=P[l,0],y=P[l,1],beta4x=sp[0][l,0],beta4y=sp[0][l,1],beta41x=sp[1][l,0],beta41y=sp[1][l,1],alpha4x=B['cats'][idx,0],alpha4y=B['cats'][idx,1],alpha41x=B['extra'][idx,0],alpha41y=B['extra'][idx,1],kappa4=k[idx]*f,gamma4=g[idx]*f,mu4=mu[l],psi41=psi[idx],delay41_days=times[l],delay4_days_integral=time4[l])
  R.append(vals);rows.append(vals)
 G[str(fam)]=[tab,rows,enc(Path('lens/arc%d.jpg'%fam).read_bytes())]
T=pd.DataFrame(S);T.to_csv('lens/systems.csv',index=False);pd.DataFrame(R).to_csv('lens/rays.csv',index=False);test=pd.DataFrame(V,columns='family i j dt41_days dt4_days_integral min_dt41_shifted_source max_dt41_shifted_source psi41_check_asec2 psi4_loop_asec2'.split());test.to_csv('lens/time_checks.csv',index=False)
print(len(R),len(S),T.median().round(4));print(T.round(3).head(10).to_string(index=False));print(test.head(5).round(4).to_string(index=False))
print('41 check',np.percentile(abs(test.psi41_check_asec2),[50,90,100]))
print('4 closure',np.percentile(abs(test.psi4_loop_asec2),[50,90,100]))
grid=np.linspace(-93,93,560);X,Y=np.meshgrid(grid,grid[::-1]);xy=np.c_[X.ravel(),Y.ravel()]
world=w.all_pix2world(xy/(abs(h['CDELT1'])*3600)+w.wcs.crpix-1,0)
for name in ['kappa','gamma']:
 a=sample('cats',name,world[:,0],world[:,1]).reshape(X.shape);np.save('lens/'+name+'.npy',a)
A=np.load('lens/kappa.npy');pix=np.uint8(np.clip(255*np.log1p(A*4)/np.log(13),0,255));heat=cv.applyColorMap(pix,cv.COLORMAP_INFERNO)
cv.imwrite('lens/density.jpg',heat);Path('assets/lens').write_text(json.dumps([G,enc(Path('lens/density.jpg').read_bytes())],allow_nan=False,default=float))
