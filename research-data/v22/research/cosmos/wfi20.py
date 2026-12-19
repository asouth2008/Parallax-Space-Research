from extra20 import *
import concurrent.futures as cf
def obtain(n):
 t=downloads(n);return t[(t.optical_element.isin(['F158','F184','F213']))&(t.program==1054)].drop_duplicates('optical_element')
def project(n,k,N=200):
 p=V/k
 if not p.exists():p=Path('vault19')/k
 with asdf.open(p) as f:
  v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
  y,x=np.mgrid[-N:N+1,-N:N+1]*.11
  a,b=pts[n];xx,yy=w.invert(a-x/3600/np.cos(np.radians(b)),b-y/3600,with_bounding_box=False)
  x0,y0=max(0,int(xx.min())-2),max(0,int(yy.min())-2)
  s=np.s_[y0:int(yy.max())+4,x0:int(xx.max())+4]
  z=np.array(v['data'][s])*fac;q=np.array(v['dq'][s]);z[q&3>0]=np.nan
  a=map_coordinates(z,[yy-y0,xx-x0],order=1,cval=np.nan).astype('f4')
  key=n+'_'+k[-19:-9];d=dict(field=n,key=key,url=base+k,date=m['exposure']['start_time'].isot,coverage=np.isfinite(a).mean(),digest=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),factor=fac)
  print(key,d['coverage'],np.nanpercentile(a,[5,50,95]),flush=True)
  np.save(V/(key+'.npy'),a);(V/(key+'.json')).write_text(json.dumps(d))
if __name__=='__main__':
 for n in ['arches','pistol']:
  t=obtain(n);print(n,t.fileSetName.tolist(),flush=True);get(t)
  for k in t.fileSetName:project(n,k+'_cal.asdf')
 for k in downloads('sgrb').query("optical_element=='F184'").fileSetName:project('sgrb',k+'_cal.asdf')
