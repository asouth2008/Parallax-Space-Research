from cut18 import *
def products():
 return {n+'_cal.asdf':base+n+'_cal.asdf' for n in read('ngc1317roman').fileSetName if ('wfi02' in n and n.split('_')[1] in ('0012','0024') and ('f062' not in n or '0024' in n)) or ('wfi05' in n and n.split('_')[1]=='0005' and 'f062' not in n) or ('wfi05' in n and n.split('_')[1]=='0012' and 'f062' in n)}
def run():
 imgs={};rows=[]
 for k,u in products().items():
  if not (V/k).exists():print('missing',k);continue
  with asdf.open(V/k) as f:
   v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
   y,x=np.mgrid[-180:181,-180:181]*.20
   xx,yy=w.invert(*world(x,y),with_bounding_box=False)
   x0,y0=max(0,int(xx.min())-2),max(0,int(yy.min())-2)
   s=np.s_[y0:int(yy.max())+4,x0:int(xx.max())+4]
   z=np.array(v['data'][s])*fac;q=np.array(v['dq'][s]);z[q&3>0]=np.nan
   a=map_coordinates(z,[yy-y0,xx-x0],order=1,cval=np.nan).astype('f4')
   key=k[-13:-9]+'_'+k.split('_')[2][-1]
   imgs[key]=a;rows.append(dict(key=key,url=u,date=m['exposure']['start_time'].isot,coverage=np.isfinite(a).mean(),digest=hashlib.file_digest((V/k).open('rb'),'sha256').hexdigest(),factor=fac))
   print(key,np.isfinite(a).mean(),np.nanpercentile(a,[5,50,95]),flush=True)
 np.savez_compressed(V/'roman.npz',**imgs);(V/'roman.json').write_text(json.dumps(rows))
if __name__=='__main__':
 sources13.V=V;sources13.fetch(products());run()
