from connect14 import *
from scipy.optimize import curve_fit
def profile(x,cont,slope,a,c,s):return cont+slope*(x-x.mean())+a*np.exp(-.5*((x-c)/s)**2)
def run():
 data=[];fits14=[];meta=[];plots=[]
 for k in ['lines1.fits','lines3.fits','hb1.fits']:
  if not (P/k).exists():continue
  with fits.open(P/k) as f:
   h=f[1].header;z=f[1].data;date=f[0].header['DATE-OBS'];y0,x0=np.indices(z.shape[1:]);im=np.nanmedian(z,axis=0);yy,xx=np.unravel_index(np.nanargmax(im),im.shape)
   for i in range(4):
    m=np.hypot(x0-xx,y0-yy)<4
    weight=np.where(m,np.maximum(im-np.nanmedian(im),0),0)
    xx=(weight*x0).sum()/weight.sum();yy=(weight*y0).sum()/weight.sum()
   w=h['CRVAL3']+h['CD3_3']*(np.arange(z.shape[0])+1-h['CRPIX3'])
   r=np.hypot(x0-xx,y0-yy)*.2
   c=np.nanmean(z[:,r<=.6],1);ring=np.nanmean(z[:,(r>1.25)&(r<2)],1)
   meta.append([k,date,xx,yy,(P/(k+'.url')).read_text(),hashlib.file_digest((P/k).open('rb'),'sha256').hexdigest()])
   for i,l in enumerate(w):data.append([k,l,c[i],ring[i]])
   models=[('Hbeta',4861.35,4862.5,c,-1)] if k.startswith('hb') else [('Halpha',6562.79,6564,c,-1),('Halpha',6562.79,6584.6,ring,1),('NII',6583.45,6605.4,ring,1)]
   marks=[]
   for line,rest,expected,y,sign in models:
    q=abs(w-expected)<(9 if sign==-1 else 7)
    x=w[q];a=y[q];bg=np.median(a);guess=[bg,0,a[np.argmax(sign*a)]-bg,expected,1.6]
    pars,err=curve_fit(profile,x,a,p0=guess,bounds=([-np.inf,-np.inf,-np.inf,expected-3,.6],[np.inf,np.inf,np.inf,expected+3,5]))
    center=pars[3];velocity=299792.458*(center/rest-1)
    fits14.append([k,line,'core' if sign<0 else 'ring',center,np.sqrt(err[3,3]),velocity,velocity-1057,*pars[[0,2,4]]]);marks.append(float(center))
   # Archive spectra and an integral-field image for the light source.
   im=np.nan_to_num(im);im=np.arcsinh(np.maximum(im,0)/10)
   plots.append(dict(file=k,date=date,marks=marks,white=jpg(np.uint8(255*im[::-1]/im.max()))))
 a=pd.DataFrame(data,columns='file wave core ring'.split())
 b=pd.DataFrame(fits14,columns='file line aperture center_A fiterr_A optical_kms rel_kms continuum amplitude sigma_A'.split())
 print(b.round(3).to_string(index=False))
 return {'line_spectra':a,'line_fits':b,'line_sources':pd.DataFrame(meta,columns='file utc centroid_x centroid_y url sha256'.split())},plots
if __name__=='__main__':
 frames,plots=run()
 for k,a in frames.items():save(k,a)
 pack('line14',dict(plots=plots,fits=compact(frames['line_fits']),data=compact(frames['line_spectra'])))
