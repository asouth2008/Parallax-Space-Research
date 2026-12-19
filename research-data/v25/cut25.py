"""Fetch immutable Roman IDs and retain small numerical cutouts. Run from a fresh directory."""
import json,os,hashlib,numpy as np,asdf,subprocess,tempfile,sys
from pathlib import Path
from scipy.ndimage import map_coordinates
from scipy.interpolate import RectBivariateSpline
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('sites.json'))['results']
coords={'A':[55.566163,-47.218395],'B':[264.343789,73.128312],'P':[136.35380361864,-70.06509318586]}
def group(p,day,band,det,n):
 rows=sorted([r for r in a if r['program']==p and r['exposure_start_time'][5:10]==day and r['detector']==det and r['optical_element']==band and r['exposure_type']=='WFI_IMAGE'],key=lambda r:r['exposure_start_time'])
 return [r['fileSetName'] for r in rows[:n]]
def choose():
 out=[]
 for band in ['F158','F106','F184']:
  for day,det in [('11-05','WFI02'),('11-16' if band!='F106' else '11-17','WFI02'),('11-16' if band!='F106' else '11-17','WFI05'),('12-15','WFI02')]:
   out.extend(group(1089,day,band,det,3 if band=='F158' or day=='12-15' else 2))
  if band=='F158':
   for day in ('11-07','12-01','12-07'):out.extend(group(1084,day,band,'WFI03' if day=='12-07' else 'WFI01',4))
   for day,det in [('12-04','WFI05'),('12-05','WFI08')]:out.extend(group(1097,day,'F184',det,2))
 return out
def one(k):
 path=Path('work')/(k+'.npz')
 if path.exists() and np.isfinite(np.load(path)['z'][320,320]):return
 name=k+'_cal.asdf'
 tag={'r01089':'A','r01084':'B','r01097':'P','r01098':'P'}[k[:6]]
 ra,dec=coords[tag]
 with tempfile.TemporaryDirectory(dir='work') as where:
  p=Path(where)/name
  url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+name
  subprocess.run(['curl','--max-time','210','-fsSL','--retry','1',url,'-o',str(p)],check=True)
  with p.open('rb') as h:sha=hashlib.file_digest(h,'sha256').hexdigest()
  with asdf.open(p,memmap=True) as f:
   d=f['roman'];m=d['meta'];w=m['wcs'];ph=m['photometry'];cx,cy=map(float,w.invert(ra,dec))
   assert 0<cx<4088 and 0<cy<4088,(k,cx,cy)
   N=641;step=.11;u=np.linspace(-320,320,33);xx,yy=np.meshgrid(u,u)
   gx,gy=w.invert(ra-xx*step/(3600*np.cos(np.deg2rad(dec))),dec-yy*step/3600,with_bounding_box=False)
   assert np.isfinite(gx+gy).all()
   q=np.arange(-320,321)
   x,y=[RectBivariateSpline(u,u,t)(q,q) for t in (gx,gy)]
   sl=np.s_[max(0,int(cy)-540):int(cy)+541,max(0,int(cx)-540):int(cx)+541]
   dq=np.array(d['dq'][sl]);v=np.array(d['data'][sl],float);e=np.array(d['err'][sl],float)
   valid=np.isfinite(v+e)&((dq&3)==0)
   yy=y-sl[0].start;xx=x-sl[1].start
   def project(t):return map_coordinates(np.where(valid,t,np.nan),[yy,xx],order=1,cval=np.nan)*ph['conversion_megajanskys']
   z=project(v);error=project(e);flag=map_coordinates(dq,[yy,xx],order=0,cval=1)
   i,j=round(cx)-sl[1].start,round(cy)-sl[0].start
   stamp=np.s_[max(j-15,0):j+16,max(i-15,0):i+16]
   r=dict(field=tag,id=name,sha256=sha,bytes=p.stat().st_size,created=m['file_date'].isot,center=[ra,dec],xy=[cx,cy],conv=ph['conversion_megajanskys'],calErr=ph['conversion_megajanskys_uncertainty'],sr=ph['pixel_area'],step=step,valid=float(np.isfinite(z).mean()),start=m['exposure']['start_time'].isot,end=m['exposure']['end_time'].isot,url=url)
   np.savez(path,z=z.astype('f4'),e=error.astype('f4'),flag=flag,raw=v[stamp].astype('f4'),dq=dq[stamp],err=e[stamp].astype('f4'),record=json.dumps(r,default=float))
   print(k,round(cx),round(cy),round(r['valid'],3),flush=True)
def fetch(k):
 try:one(k)
 except Exception as e:print('Failed',k,str(e)[:200],flush=True)
if __name__=='__main__':
 Path('work').mkdir(exist_ok=True)
 ids=sys.argv[1:] or [k for k in choose() if k!='r0109702013001001001_0001_wfi08_f184']+["r0109701002001001001_0011_wfi05_f184","r0109701002001001001_0012_wfi05_f184","r0109702013001001001_0099_wfi08_f184","r0109702013001001001_0100_wfi08_f184","r0109702013001001001_0108_wfi08_f184","r0109702013001001001_0110_wfi08_f184"]
 with ThreadPoolExecutor(3) as pool:list(pool.map(fetch,ids))
