from paths13 import *
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
def run():
 a,stars=atlas13()
 # Store catalog index order in a packed display cache. High precision stays in the source tables.
 data=np.column_stack([(a.ra%360)/360,(a.dec+90)/180,np.log10(a.pc)/11])
 assert data.min()>=0 and data.max()<=1
 index=a.groupby('family',sort=False).size().to_dict()
 pack('space13',dict(families=index,v=base64.b64encode(np.rint(data*65535).astype('<u2').tobytes()).decode()))
 s=(V/'qso.tsv').read_text().splitlines();i=next(i for i,k in enumerate(s) if k.startswith('_r\t'));d=dict(zip(s[i].split('\t'),s[i+3].split('\t')))
 ra,de=float(d['RAJ2000']),float(d['DEJ2000']);q=pd.read_csv(R/'sky_passages.csv').query('body=="Jupiter"').iloc[0]
 assert q.ra==ra and q.dec==de
 text=(V/'jupiter.txt').read_text();t=[]
 for l in text.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines():
  r=l.split(',');x,y=np.array(r[3:5],float)
  t.append(dict(utc=r[0].strip(),ra=x,dec=y,east=(x-ra)*3600*np.cos(np.radians(de)),north=(y-de)*3600,eq=float(r[5])/2,polar=float(r[5])/2*66854/71492,au=float(r[8]),light_minutes=float(r[10]),sun_sep=float(r[11])))
 t=pd.DataFrame(t);assert len(t)==181
 t['sep']=np.hypot(t.east,t.north);t['earth_radius']=np.degrees(np.arcsin(6378.137/(AU*t.au)))*3600
 save('horizons_jupiter',t)
 cs=CubicSpline(np.arange(len(t)),t[['east','north','eq','polar','earth_radius']])
 sep=lambda m:np.linalg.norm(cs(m)[:2]);c=minimize_scalar(sep,bounds=(0,180),method='bounded').x
 def contact(r):
  fun=lambda m:sep(m)-r(cs(m))
  return brentq(fun,0,c),brentq(fun,c,180)
 events=[]
 for k,r in [('equatorial',lambda x:x[2]),('polar',lambda x:x[3]),('polar_less_earth',lambda x:x[3]-x[4])]:
  l,h=contact(r)
  events.append(dict(model=k,start_min=l,closest_min=c,end_min=h,sep=sep(c),limit=r(cs(c)),duration=h-l))
 events=pd.DataFrame(events);print(events,cs(c),flush=True);save('jupiter_bounds',events)
 rows=[];sources=[]
 for name in ['dr17.fits','dr16.fits','dr12.fits','qso.tsv','jupiter.txt']:
  p=V/name
  sources.append(dict(file=name,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),url=Path(str(p)+'.url').read_text()))
  if p.suffix!='.fits':continue
  with fits.open(p) as f:
   h=f[0].header;z=float(f[2].data['Z'][0])
   rows.append(dict(file=name,ra=h['PLUG_RA'],dec=h['PLUG_DEC'],plate=h['PLATEID'],fiber=h['FIBERID'],mjd=h['MJD'],classification=f[2].data['CLASS'][0],pipeline_z=z,visual_z=float(d['z']),imag=float(d['imag'])))
   if name=='dr17.fits':
    v=f[1].data
    t0=pd.DataFrame(dict(nm=10**v['loglam'].astype(float)/10,flux=v["flux"].astype(float),ivar=v["ivar"].astype(float),mask=v["and_mask"].astype(int),fit=v["model"].astype(float)))
    save('qso_pixels',t0)
    t0=t0.query('ivar>0 and mask==0').copy()
    t0['sum']=t0.flux*t0.ivar
    y=t0.groupby(np.floor(t0.nm)).agg({'nm':'mean','sum':'sum','ivar':'sum','fit':'mean'});y['value']=y['sum']/y.ivar
    spec=y[['nm','value','fit']].values.round(4).tolist()
 source=pd.DataFrame(rows);print(source);save('qso_reductions',source);save('cross_sources',pd.DataFrame(sources))
 pack('giant13',dict(track=compact(t,9),bounds=compact(events,8),spectra=compact(source,9),spec=spec,name=q['name'],ra=ra,dec=de))
 # Intersection in both filters at each shared location, including the uncovered cases as failures
 m=pd.read_csv(R/'detector_matches.csv').groupby(['frame','X','Y','component']).max().reset_index()
 rows=[]
 for i in [410,412]:
  x=m[m.frame==i].reset_index();y=m[m.frame==i+1].reset_index()
  assert (x[['X','Y','component']]==y[['X','Y','component']]).all().all()
  for k in ['nearest_hot','hot_0','negative_0','hot_-8','hot_8']:
   ok=x[k]&y[k];rows.append(dict(visit=i,criterion=k,n=len(x),both=int(ok.sum()),components=x.component.nunique(),hit_components=x[ok].component.nunique()))
 rows=pd.DataFrame(rows);save('dq_check',rows);print(rows)
if __name__=='__main__':run()
