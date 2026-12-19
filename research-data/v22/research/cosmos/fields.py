from mapdata import *
import cv2 as cv,sqlite3,math
from astropy.cosmology import Planck18 as cos
from itertools import combinations
def b64(b):return base64.b64encode(b).decode()
def img(p,w=885):
 a=cv.imread(p) if isinstance(p,str) else p
 if a.shape[1]>w:a=cv.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv.INTER_AREA)
 return 'data:image/jpeg;base64,'+b64(cv.imencode('.jpg',a,[cv.IMWRITE_JPEG_QUALITY,91])[1])
def table(d):return json.loads(d.to_json(orient='records',double_precision=7))
S='../photometry/record/'
s=pd.read_csv('records/tracked.csv').set_index('target')
v=pd.concat([pd.read_csv(k) for k in [S+'comparison.csv',S+'holdout.csv','records/extra.csv','records/october.csv']]).sort_values('hours')
lead=[20186,11969,10756,18534,17046,17938,14134,7585,22757,4280,4396,13603]
D={}
for i in lead+sorted(set(v.target)-set(lead)):
 a=v[v.target==i]
 if i not in s.index:continue
 r=s.loc[i];y=a[['psf_rel','ap02_rel','ap04_rel']].values
 y=y/np.median(y[a.hours>=0],0)
 D['L'+str(i)]=[round(r.ra_deg,7),round(r.dec_deg,7),round(r.nn_arcsec,2),r.OGLE_nearest,round(r.OGLE_arcsec,2),round(r.GaiaVar_arcsec,2),round(r.VSX_arcsec,2),np.column_stack([a.hours,np.median(y,1),y]).round(5).tolist()]
J={}
for r in pd.read_csv('../photometry/jets.csv').dropna(subset='tile').itertuples():
 J[str(r.MHO)]=[round(r.ra_deg,6),round(r.dec_deg,6),str(int(r.published_PA_deg)) if np.isfinite(r.published_PA_deg) else '—',img(S+'MHO'+str(r.MHO)+'.jpg')]
a=pd.read_csv('records/JADES.csv').set_index('Unique_ID')
d=pd.read_csv('records/pairs.csv')
G=[]
for x,y in zip(d.ID1,d.ID2):
 b={x,y}
 for a0 in G.copy():
  if a0&b:b|=a0;G.remove(a0)
 G.append(b)
im=cv.imread('raw/webb.jpg')
U=[];checks=[];ind=[]
for i,t in enumerate(sorted(G,key=len,reverse=True)):
 orig=a.loc[sorted(t)].copy();orig['key']=[str(int(k)) if k>0 else name for k,name in zip(orig.NIRCam_DR5_ID,orig.index)]
 r=orig.sort_values('O3_5007_4',ascending=False).drop_duplicates('key').sort_index()
 p=r[['x','y']].values*2;center=(p.max(0)+p.min(0))*.5;size=round(max(115,np.ptp(p,axis=0).max()/2+54))
 x,y=np.maximum([size,size],np.minimum(center,[im.shape[1]-size,im.shape[0]-size])).astype(int)
 z=im[y-size:y+size,x-size:x+size].copy()
 for j,(_,e) in enumerate(r.iterrows()):
  xx,yy=round(2*e.x-x+size),round(2*e.y-y+size)
  cv.circle(z,(xx,yy),14,(116,231,255),1,cv.LINE_AA);cv.putText(z,str(j+1),(xx+12,yy-9),0,.5,(255,255,255),1,cv.LINE_AA)
 cv.imwrite('records/g%02d.jpg'%i,z,[cv.IMWRITE_JPEG_QUALITY,96])
 ind.extend([[i,k,b.key,int(k in r.index)] for k,b in orig.iterrows()])
 for (n,m),(f,g) in combinations(r.iterrows(),2):
  sep=SkyCoord(m.RA_TARG,m.Dec_TARG,unit='deg').separation(SkyCoord(g.RA_TARG,g.Dec_TARG,unit='deg')).arcsec
  red=(m.z_Spec+g.z_Spec)*.5;dv=299792.458*abs(m.z_Spec-g.z_Spec)/(1+red);kpc=sep*cos.kpc_proper_per_arcmin(red).value/60
  checks.append([i,n,f,sep,kpc,dv,int(.8<sep<12 and kpc<50 and dv<500)])
 U.append([img(z),list(r.index),len(orig),len(r)])
pd.DataFrame(ind,columns='group Unique_ID camera_key representative'.split()).to_csv('records/components.csv',index=False)
df=pd.DataFrame(checks,columns='group name1 name2 arcsec kpc dv passes'.split());df.to_csv('records/unique_pairs.csv',index=False)
print(df.head(6));print(len(df),df.passes.sum(),len(U))
data={}
for k,r in a[a.z_Spec_flag.isin(['A','B','C'])].iterrows():
 data[k]=[r.z_Spec_flag,int(r.NIRCam_DR5_ID),r.ObsDate,[x.split('_')[0] for x in ['O3_5007_4','HBaB_4861_4','Ne3_3869_4','O2_3727_4','HBaA_6563_4','He2_4686_4','C3_1907_4'] if r.get(x,0)>=5],round(r.R3,2) if min(r.O3_5007_4,r.HBaB_4861_4)>=5 and np.isfinite(r.HBaB_4861_4) else None,round(r.z_Spec,6),round(r.RA_TARG,6),round(r.Dec_TARG,6),round(r.lookback_Gyr,4)]
A={}
for f in glob.glob('../log/?_f*.npz'):
 n=np.load(f)['data'];h=len(n)//2
 cut=n[h-100:h+101,h-100:h+101][::-1];v=np.nanmedian(cut)
 g=np.arcsinh((cut-v)/(np.nanpercentile(cut,99.8)-v)*50)
 A.setdefault(Path(f).stem[0],{})[Path(f).stem[2:].upper()]=img(np.clip(28+48*g,0,255).astype('uint8'))
Fs={k:table(pd.read_csv('../log/'+k+'.csv')) for k in ['feature','pair','gravity','chemistry','motion']}
phot=pd.concat([pd.read_csv(S+'colors.csv'),pd.read_csv('records/early.csv')])
phot=phot[phot.good][['target','band','utc','psf_flux','psf_flux_err']].sort_values('utc')
Fs.update(dict(phot=table(phot),lmc=D,jets=J,groups=U,meta=data,pairs=table(df),arcs=A,orion=img('../Orion-comparison.jpg'),frames=img(S+'frames.png'),gc=img('../photometry/eye.png',1300),gctable=table(pd.read_csv(S+'GC.csv').query('id0==11089'))))
Path('assets/fields').write_text(json.dumps(Fs,separators=(',',':'),allow_nan=False))
