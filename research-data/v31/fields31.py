from core31 import *
centres=[(202.469,47.195),(202.4617667,47.2107861)]
def gas(ra,dec):
 b=gzip.decompress((R/'co.fits.gz').read_bytes())
 # GILDAS includes BLANK=NAN, invalid on floating point FITS. Strip only the offending card in memory.
 i=b.index(b'BLANK   =');assert b'NAN' in b[i:i+80]
 a,h=fits.getdata(io.BytesIO(b[:i]+b' '*80+b[i+80:]),header=True)
 w=WCS(h);assert a.shape==(601,935) and h['BUNIT'].strip()=='K.KM/S'
 x,y=w.world_to_pixel_values(*coords(ra,dec))
 c,d=w.pixel_to_world_values(x,y);ref=coords(ra,dec)
 err=np.max(np.hypot((c-ref[0])*.68,d-ref[1]))*3600
 assert err<1.e-5 and x.min()>0 and x.max()<934 and y.min()>0 and y.max()<600
 u,v=w.world_to_pixel_values(202.467038,47.201333)
 print('CO marker pixels zero-based',u,v,'closure',err,'beam',h['BMAJ']*3600,h['BMIN']*3600,h['BPA'])
 mask=map_coordinates((a>0).astype(float),[y,x],order=1)
 z=map_coordinates(a.astype(float),[y,x],order=1)
 print('CO valid',np.mean(mask>.999),np.percentile(z,[0,10,50,90,100]))
 return z,mask

def stars(z,step):
 h=smooth(z,.045/step)-smooth(z,.2/step)
 peak=np.array(np.where((h==maximum_filter(h,int(.34/step)))&(h>np.nanpercentile(h,99)))).T
 a=[]
 for y,x in peak:
  r=int(.19/step);b=z[y-r:y+r+1,x-r:x+r+1].astype(float)
  if b.shape!=(2*r+1,)*2 or not np.isfinite(b).all():continue
  b-=np.median(b); yy,xx=np.indices(b.shape)-r
  m=(b>.5*b.max());v=np.maximum(b-.25*b.max(),0);sy,sx=(v*yy).sum()/v.sum(),(v*xx).sum()/v.sum()
  if np.hypot(sy,sx)<1.4:a.append([(y+sy)*step,(x+sx)*step,2*np.sqrt(m.sum()/np.pi)*step])
 return np.array(a)
def reg(a,b):
 d,j=cKDTree(b[:,:2]).query(a[:,:2]);m=(d<.12)&(cKDTree(a[:,:2]).query(b[:,:2])[1][j]==np.arange(len(a)))
 y,x=np.median(b[j[m],:2]-a[m,:2],0)
 return dict(n=int(m.sum()),dy=y,dx=x,med=np.median(d[m]),p90=np.percentile(d[m],90),control=int((cKDTree(b[:,:2]).query(a[:,:2]+[1,0])[0]<.12).sum()))
if __name__=='__main__':
 rows=[]
 for t,(x,y) in zip('mn',centres):
  z={'r'+k:cal(t+k)for k in ['062','158']};z['co'],z['detect']=gas(x,y)
  for b in ['187n','150w','200w','300m','770w','2100w']:
   p=next(R.glob('jw0[13]*f'+b+'.meta'));v,w=sw(p,x,y);k='w'+b[:-1];z[k]=v
   row=dict(field=t,id=p.stem,valid=np.isfinite(v).mean(),medW=np.nanmedian(w),fwhm='',n='',dy='',dx='',med='',p90='',control='')
   if b in ['187n','150w','200w']:
    v2,_=sw(p,x,y,.03,750);s=stars(v2,.03)
    if b=='187n':ref=s
    row.update(fwhm=np.median(s[:,2]),**reg(ref,s))
   rows.append(row);print(row,flush=True)
  np.savez(R/(t+'31.npz'),**z)
 table('footprint.csv',rows)
