from pathlib import Path
import numpy as np,pandas as pd,cv2,base64,re,json
from scipy.ndimage import map_coordinates,gaussian_filter,gaussian_filter1d
from scipy.optimize import least_squares
from astropy.coordinates import SkyCoord
from astropy.constants import c
import astropy.units as u
def save(n,rows):
 q=pd.DataFrame(rows);q.to_csv('records/'+n+'.csv',index=False);return json.loads(q.to_json(orient='records',double_precision=6))
def encode(path):return 'data:image/jpeg;base64,'+base64.b64encode(Path(path).read_bytes()).decode()
raw=Path('flash/SN.jpg').read_bytes()
def seq(field):
 v=raw.split(b'<avm:Spatial.'+field+b'>')[1].split(b'</rdf:Seq>')[0]
 return np.array([float(q) for q in re.findall(b'<rdf:li>([^<]+)',v)])
pix=abs(seq(b'Scale')[0])*3600
assert list(seq(b'ReferenceDimension'))==[1077,1050]
ra,dec=seq(b'ReferenceValue')
hst=cv2.imread('flash/hseq.jpg')[:,:,::-1].astype(float)
web=cv2.imread('flash/SN.jpg')[:,:,::-1].astype(float)
# Polar scans in a broad annulus. Peaks and local half-height centers sample different ridges.
th=np.arange(144)*np.pi/72
def project(par,angles=th):
 x,y,a,b,o=par
 return np.array([x+a*np.cos(angles)*np.cos(o)-b*np.sin(angles)*np.sin(o),y+a*np.cos(angles)*np.sin(o)+b*np.sin(angles)*np.cos(o)])
def res(par,pts):
 x,y,a,b,o=par;X,Y=pts-[ [x],[y] ];cc,ss=np.cos(o),np.sin(o)
 return (np.hypot((cc*X+ss*Y)/a,(cc*Y-ss*X)/b)-1)*np.sqrt(a*b)
def fit(par,pts):
 return least_squares(res,par,args=(pts,),loss='soft_l1',f_scale=3,max_nfev=40).x
def scan(arr,init,method,sig):
 img=gaussian_filter(arr,sig);q=np.linspace(.77,1.23,121);xy=project(init);cen=np.array(init[:2])[:,None]
 pts=cen[:,:,None]+(xy-cen)[:,:,None]*q
 val=map_coordinates(img,pts[::-1],order=1)
 peak=val.argmax(1);base=np.min(val,1);top=np.max(val,1)
 if method=='peak':r=q[peak]
 else:
  w=np.maximum(val-(base+.55*(top-base))[:,None],0)**1.5
  r=np.sum(q*w,axis=1)/np.maximum(w.sum(1),1e-9)
 good=(peak>2)&(peak<118)&(top-base>6)
 xy=cen+(xy-cen)*r
 par=fit(init,xy[:,good])
 return par,xy,top,good
def inclination(v):return np.degrees(np.arccos(v[3]/v[2]))
def estimate(v):
 a=v[2]*pix;incl=inclination(v)
 R=6.23e17*u.cm
 return dict(a_arcsec=a,b_arcsec=v[3]*pix,implied_kpc=R.to_value(u.kpc)/np.deg2rad(a/3600),first_day=(R/c).to_value(u.d)*(1-np.sin(np.deg2rad(incl))),last_day=(R/c).to_value(u.d)*(1+np.sin(np.deg2rad(incl))))
meas=[];ridges=[];boot=[]
for t,year in enumerate([1994,1998,2003,2007,2012,2016,2022]):
 h=t<6;i,j=t%3,t//3
 im=hst[420*j:420*(j+1),540*i:540*(i+1)] if h else web
 init=[270,211,191,139,0] if h else [530,535,115,84,-.15]
 for k,im1 in enumerate([im.mean(2),im[:,:,0],im[:,:,1],im[:,:,2]]):
  for method in ['peak','core']:
   for sig in [2,4]:
    par,pts,bright,good=scan(im1,init,method,sig)
    main=k==0 and method=='core' and sig==2
    avg=bright.mean()
    row=dict(year=year,channel=['rgb','r','g','b'][k],method=method,sigma=sig,main=int(main),x=par[0],y=par[1],a=par[2],b=par[3],angle=par[4],inclination=inclination(par),used=good.sum(),mad_px=np.median(abs(res(par,pts[:,good]))),**({} if h else estimate(par)))
    meas.append(row)
    if not main:continue
    for l in range(144):ridges.append(dict(year=year,angle=l*2.5,x=pts[0,l],y=pts[1,l],peak=bright[l],used=int(good[l]),resid=res(par,pts)[l]))
    for m in range(12):
     v=fit(init,pts[:,good&(np.arange(144)//12!=m)])
     boot.append(dict(year=year,omit_from=m*30,a=v[2],b=v[3],inclination=inclination(v),**({} if h else estimate(v))))
a=save('ring_fits',meas);b=save('ring_ridges',ridges);s=save('ring_blocks',boot)
df=pd.DataFrame(meas)
print(df[df.main==1].round(3).to_string(index=False))
print(df.groupby('year').inclination.agg(['min','max']).round(2));print(df[df.year==2022][['a_arcsec','implied_kpc','inclination']].agg(['min','max']));print(pd.DataFrame(boot).groupby('year').inclination.agg(['min','max']).round(3))
t=pd.read_csv('records/tracked.csv');t['from_SN1987A_deg']=SkyCoord(ra,dec,unit='deg').separation(SkyCoord(t.ra_deg,t.dec_deg,unit='deg')).deg
near=t.sort_values('from_SN1987A_deg')[['target','ra_deg','dec_deg','from_SN1987A_deg']];print(near.head(3));print(near[near.target.isin([11969,20186])])
near=save('lmc_angles',near)
Path('assets/echo87').write_text(json.dumps(dict(h=encode('flash/hseq.jpg'),w=encode('flash/SN.jpg'),scale=pix,ra=ra,dec=dec,fits=a,ridges=b,blocks=s,near=near),separators=(',',':')))
