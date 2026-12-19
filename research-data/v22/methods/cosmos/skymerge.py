from pathlib import Path
from astropy.cosmology import Planck18
from astropy.coordinates import SkyCoord
import numpy as np,pandas as pd,cv2,base64,hashlib,json
from urllib.parse import urlparse,parse_qs
def csv(k):return pd.read_csv('records/'+k+'.csv')
def jpg(p,sz):
 a=cv2.imread(str(p));return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',cv2.resize(a,(sz,round(a.shape[0]*sz/a.shape[1])),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])[1]).decode()
def mat(a):return json.loads(a.to_json(orient='values',double_precision=6))
def save(k,v):Path('assets/'+k).write_text(json.dumps(v,allow_nan=False,separators=(',',':')))
d=csv('spirals')
r=csv('rotation');s=csv('rotation_summary')
data={}
for g in d.merge(s,on='name').itertuples():
 path=Path('sky/gal-'+g.name+'.jpg')
 img=jpg(path,440) if g.picture else ''
 size=544*float(parse_qs(urlparse(Path(str(path)+'.url').read_text()).query)['pixscale'][0])/60 if img else 0
 data[g.name]=[g.d,g.inc,g.Qual,g.MHI,g.eligible,g.median_outer_gap,g.excess_stress,mat(r[r.name==g.name].iloc[:,2:8]),img,size]
save('rotations',data)
a=csv('refsdal_images');f=csv('refsdal_flux');scores=csv('refsdal_delays')
C=csv('deep');C=C[~C.name.str.startswith('Refsdal')].copy()
for i in a.itertuples():
 c=SkyCoord(i.RA,i.Dec,unit='deg').galactic
 C.loc[len(C)]=['Refsdal · '+i.Obj,i.RA,i.Dec,1.49,Planck18.comoving_distance(1.49).value/1000,Planck18.lookback_time(1.49).value,c.l.deg,c.b.deg]
C.to_csv('records/deep.csv',index=False)
Path('assets/deep').write_text(C.round(dict(ra=6,dec=6,z=6,d=5,time=5,l=5,b=5)).to_json(orient='split',index=False))
save('event',dict(pic=jpg('sky/ref.jpg',1050),im=mat(a[['Obj','RA','Dec','sep_S1']]),lc=mat(f.iloc[:,:5]),score=mat(csv('refsdal_profile')),ratio=mat(scores.groupby('lag')[['ratio125','ratio160']].median())))
q=pd.read_csv('lens/solutions.csv');u=pd.read_csv('lens/refit39.csv');scan=pd.read_csv('lens/fold_scan.csv')
save('audit',dict(s={t:[mat(q[(q.model==t)&(q.method=='all')][['family','matched','n','span_days','rms_image_arcsec']]),mat(u[u.model==t][['image','west','north','delay_days','offset_arcsec','potential_days']]),mat(scan[scan.model==t][['matched','span_days','rms_image_arcsec']])] for t in ['extra','cats','glafic']}))
cross=[]
for i in csv('group').itertuples():
 x=d[d.name.str.replace('NGC0','NGC')==i.name.replace(' ','')]
 if len(x):
  n=x.iloc[0];sep=SkyCoord(i.ra,i.dec,unit='deg').separation(SkyCoord(n.ra,n.dec,unit='deg')).arcsec
  cross.append([i.name,n['name'],sep,i.d/1000,n.d])
pd.DataFrame(cross,columns=['local_name','name','sep_arcsec','local_Mpc','sparc_Mpc']).to_csv('records/cross.csv',index=False)
print(cross)
sources=[]
for p in sorted(Path('sky').glob('*.url')):
 raw=p.with_suffix('')
 if raw.name in ['spark','sptsv','refdata','ltg','rot.zip','ref.jpg','ref.pdf'] or raw.name.startswith('gal-'):
  sources.append([str(raw),raw.stat().st_size,hashlib.file_digest(raw.open('rb'),'sha256').hexdigest(),p.read_text()])
pd.DataFrame(sources,columns=['path','bytes','sha256','url']).to_csv('records/other_sources.csv',index=False)
