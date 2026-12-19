from ulx15 import *
from skynodes import *
from scipy.ndimage import maximum_filter,gaussian_filter
import json
ra,dec=p.ra.deg,p.dec.deg
C=np.cos(np.deg2rad(dec))
def world(e,n):return ra+e/3600/C,dec+n/3600
def meta(file):
 return dict(product=file.name,url=Path(str(file)+'.url').read_text().strip(),sha256=hashlib.file_digest(file.open('rb'),'sha256').hexdigest())
def stamps():
 obs=[];im={}
 for file in sorted(V.glob('*.asdf')):
  with asdf.open(file) as f:
   v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys'])
   x,y=np.rint(w.invert(ra,dec,with_bounding_box=False)).astype(int)
   h,g=np.mgrid[-100:101,-100:101]*.06
   xx,yy=w.invert(*world(-g,-h),with_bounding_box=False)
   s=np.s_[max(0,y-70):y+71,max(x-70,0):x+71]
   z=np.array(v['data'][s])*fac;q=np.array(v['dq'][s]);z[q&3>0]=np.nan
   k=file.name[-13:-9]+'_'+file.name.split('_')[1][-1]
   im[k]=map_coordinates(z,[yy-max(0,y-70),xx-max(x-70,0)],order=1,cval=np.nan)
   obs.append(dict(**meta(file),id=k,date=m['exposure']['start_time'].isot,px=x,py=y,valid=np.isfinite(im[k]).mean()))
   print(k,np.nanmax(im[k]),flush=True)
 np.savez_compressed(V/'roman.npz',**im);save('wfi_frames',pd.DataFrame(obs))
def catalogs():
 tracks=[];a=[]
 for path in sorted(V.glob('*.parquet')):
  t=pd.read_parquet(path);b=path.name.split('_')[-2]
  tracks.append(dict(**meta(path),band=b,n=len(t)))
  t=t[(t.psf_flags==0)&(t.image_flags==0)&(t.warning_flags==0)&(t.psf_flux>5*t.psf_flux_err)&(t.psf_flux_err>0)].copy()
  t['e']=(t.ra-ra)*C*3600;t['n']=(t.dec-dec)*3600
  a.append(t['ra dec e n psf_flux psf_flux_err'.split()].assign(band=b))
 d=pd.concat(a);save('wfi_catalog',d.round(9));save('wfi_source',pd.DataFrame(tracks))
 print(d.groupby('band').size())
if __name__=='__main__':catalogs();stamps()
