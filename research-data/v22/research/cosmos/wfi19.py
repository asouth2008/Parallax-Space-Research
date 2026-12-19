from center19 import *
def wfi(n):
 t=rom(n)
 t=t[t.fileSetName.str.startswith('r0105405')|t.fileSetName.str.endswith('f158')]
 return {k+'_cal.asdf':base+k+'_cal.asdf' for k in t.groupby('optical_element').head(1).fileSetName if k.endswith(('f158','f184','f213'))}
def run(n):
 for k,u in wfi(n).items():
  if not (V/k).exists():continue
  with asdf.open(V/k) as f:
   v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
   y,x=np.mgrid[-200:201,-200:201]*.11
   xx,yy=w.invert(*world(x,y,n),with_bounding_box=False)
   x0,y0=max(0,int(xx.min())-2),max(0,int(yy.min())-2)
   s=np.s_[y0:int(yy.max())+4,x0:int(xx.max())+4]
   z=np.array(v['data'][s])*fac;q=np.array(v['dq'][s]);z[q&3>0]=np.nan
   a=map_coordinates(z,[yy-y0,xx-x0],order=1,cval=np.nan).astype('f4')
   key=n+'_'+k[-13:-9]
   d=dict(field=n,key=key,url=u,date=m['exposure']['start_time'].isot,coverage=np.isfinite(a).mean(),digest=hashlib.file_digest((V/k).open('rb'),'sha256').hexdigest(),factor=fac)
   print(key,d['coverage'],np.nanpercentile(a,[5,50,95]),flush=True)
   np.save(V/(key+'.npy'),a);(V/(key+'.json')).write_text(json.dumps(d))
if __name__=='__main__':
 for n in centers:sources13.V=V;sources13.fetch(wfi(n));run(n)
