from ray import *
from itertools import combinations
def get(key):
 a,hdr=fits.getdata(fil('glafic',key),header=True)
 x,y=WCS(hdr).celestial.all_world2pix(ra,dec,0)
 return map_coordinates(a,[y,x],order=1,cval=np.nan,output=np.float64)
alpha=np.c_[get('x-arcsec-deflect'),get('y-arcsec-deflect')]
psi=get('psi')
G,im=json.load(open('assets/lensbase'))
A=((1+zL)*cos.angular_diameter_distance(zL)/c).to_value(u.day)*u.arcsec.to(u.rad)**2
stats=[];points=[];tests=[]
for family,(s,rows,_) in G.items():
 j=d.index[(d.family==int(family))&(d.zspec>zL)]
 assert list(d.MUL[j])==[r['image'] for r in rows]
 f=s['factor'];P=p[j];b=P-f*alpha[j]
 def delays(b0):
  t=(.5*((P-b0)**2).sum(1)-f*psi[j])*A/f
  return t-t.min()
 t=delays(b.mean(0));s['GLAFIC_rms']=rms(b);s['daysG']=max(t)
 for k,r in enumerate(rows):
  r.update(betaGx=b[k,0],betaGy=b[k,1],delayG=t[k],alphaGx=alpha[j[k],0],alphaGy=alpha[j[k],1],psiG=psi[j[k]])
 for l,m in combinations(range(len(j)),2):
  vals=[delays(pos)[m]-delays(pos)[l] for pos in b]
  tests.append([int(family),rows[l]['image'],rows[m]['image'],t[m]-t[l],min(vals),max(vals)])
 stats.append(s);points.extend(rows)
pd.DataFrame(points).to_csv('lens/rays.csv',index=False)
S=pd.DataFrame(stats);S.to_csv('lens/systems.csv',index=False)
T=pd.read_csv('lens/time_checks.csv',dtype={'i':str,'j':str}).drop(columns=['dtG_days','min_G_shift','max_G_shift'],errors='ignore').merge(pd.DataFrame(tests,columns='family i j dtG_days min_G_shift max_G_shift'.split()),validate='1:1')
T.to_csv('lens/time_checks.csv',index=False)
print(T.shape, T.head(3).T)
print('flips',T[T.dtG_days*T.dt41_days<0].round(2).to_string(index=False))
print(S.assign(diff=S.daysG-S.days41).sort_values('diff').iloc[[0,1,-2,-1]].round(3).to_string(index=False))
print(S.median())
Path('assets/lensbase').write_text(json.dumps([G,im],allow_nan=False))
