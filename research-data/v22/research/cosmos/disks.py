from wider import *
from astropy.coordinates import SkyCoord
import cv2,base64
from scipy.spatial import cKDTree
from astropy.cosmology import Planck18
from pathlib import Path
base=Path('records')
models=zipfile.ZipFile('sky/rot.zip')
d=d.copy()
def galpos(df):
 c=SkyCoord(df.ra.values,df.dec.values,unit='deg').galactic
 df['l']=c.l.deg;df['b']=c.b.deg
galpos(d)
axes={r[:11].strip():[float(r.split()[3]),float(r.split()[6])] for r in Path('sky/ltg').read_text().splitlines() if r[:11].strip() in set(d.Name)}
print('sample',len(axes))
d['errD']=[axes[n][0] for n in d.Name];d['errInc']=[axes[n][1] for n in d.Name]
d=d.rename(columns={'Name':'name','Dist':'d','i':'inc'})
rr=[];ss=[]
for g in d.itertuples():
 a=np.loadtxt(io.BytesIO(models.read(g.name+'_rotmod.dat')))
 assert len(a)==g.Nvel
 r,v,e,gas,disk,bulge,*_=a.T
 def sq(x):return x*abs(x)
 def bary(ml):return sq(gas)+ml*sq(disk)+1.4*ml*sq(bulge)
 vb=bary(.5);vo=v**2
 mask=(g.Qual<3)&(g.inc>=30)&(v>0)&(e/v<=.10)&(e>0)&(vb>0)
 # A deliberate stress test raises the stellar M/L and distance, lowers speeds, and increases tilt.
 high=bary(.8)*(1+g.errD/g.d)
 low=(np.maximum(0,v-e)*np.sin(np.deg2rad(g.inc))/np.sin(np.deg2rad(min(90,g.inc+g.errInc))))**2
 sel=np.arange(len(a))>=len(a)-3
 ok=bool(mask[sel].all())
 ss.append([g.name,len(a),sum(mask),ok, np.median(1-vb[sel]/vo[sel]),np.median(high[sel]/np.maximum(low[sel],1e-20)),bool(ok and np.all(high[sel]<low[sel])),bool(ok and np.all(vb[sel]<vo[sel]))])
 for j,line in enumerate(a):
  rr.append([g.name,j,*line,vo[j]*3.24077929e-14/r[j],vb[j]*3.24077929e-14/r[j],1-vb[j]/vo[j],mask[j],sel[j],high[j],low[j]])
r=pd.DataFrame(rr,columns='name idx radius_kpc speed_kms errV gas disk bulge SBdisk SBbulge observed_ms2 baryon_ms2 residual_fraction usable last3 stressed_baryon_v2 stressed_observed_v2'.split())
s=pd.DataFrame(ss,columns='name N usable eligible median_outer_gap stressed_ratio excess_stress excess_base'.split())
print(len(r),s[['eligible','usable','excess_stress','excess_base']].sum(),s[s.eligible].median_outer_gap.median())
print(s[s.name.isin(['DDO154','NGC3198','NGC7814','NGC5907'])])
print('all',s[s.eligible].nlargest(5,'median_outer_gap'))
s.to_csv(base/'rotation_summary.csv',index=False);r.to_csv(base/'rotation.csv',index=False)
d['picture']=[Path('sky/gal-'+n+'.jpg').exists() and Path('sky/gal-'+n+'.jpg').stat().st_size>6000 and n not in ['NGC7793','NGC2903'] for n in d.name]
d.to_csv(base/'spirals.csv',index=False)
print('photos',d[d.picture].name.tolist())
Path('assets/spirals').write_text(d[['name','ra','dec','d','l','b','inc','Qual','MHI','Vflat','errD','picture']].round(6).to_json(orient='split',index=False))
x=pd.read_csv('records/near.csv')
x=x.dropna(subset=['vx','vy','vz']).copy()
l,b=np.deg2rad(x[['l','b']].values.T)
P=np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)]).T*x.d.values[:,None];V=x[['vx','vy','vz']].values*1.022712165e-6
t=-(P*V).sum(1)/(V*V).sum(1)
x['years_from_epoch']=t;x['closest_pc']=np.linalg.norm(P+t[:,None]*V,axis=1);x['speed_kms']=np.linalg.norm(V,axis=1)/1.022712165e-6
x=x[abs(t)<=100000].sort_values('closest_pc')
print(x[['name','id','years_from_epoch','closest_pc','rv','epoch']].head(10))
x.to_csv(base/'approaches.csv',index=False)
