from see18 import *
from astropy.table import Table
from scipy.ndimage import gaussian_filter
from scipy.stats import spearmanr
def param():
 t=Table.read(V/'sample.fits')
 row=t[np.char.lower(np.char.strip(t['name'].astype(str)))=='ngc1317'][0]
 return {k:float(row[k]) for k in ['orient_ra','orient_dec','orient_vlsr','orient_incl','orient_posang','orient_incl_unc','dist','dist_unc','rotcur_v0']}
def inputs():
 d={}
 for k in ['strict_mom0','strict_mom1','strict_emom0','strict_emom1','broad_mom0']:
  v,h=fits.getdata(V/('co_'+k+'.fits'),header=True)
  d[k]=v.squeeze().astype(float)
 w=WCS(h).celestial;y,x=np.indices(v.squeeze().shape);u,l=w.all_pix2world(x,y,0)
 d['east']=(u-ra)*3600*np.cos(np.radians(dec));d['north']=(l-dec)*3600
 return d
def geometry(e,n,a,i):
 p=np.radians(a)
 x=e*np.sin(p)+n*np.cos(p);y=(e*np.cos(p)-n*np.sin(p))/np.cos(np.radians(i))
 return np.hypot(x,y),np.arctan2(y,x)
def solve(d,p,delta=0):
 inc=p['orient_incl']+delta
 r,t=geometry(d['east'],d['north'],p['orient_posang'],inc)
 val=d['strict_mom1'];m=d['strict_mom0']
 good=(m>5*d['strict_emom0'])&np.isfinite(val)&(d['strict_emom1']<10)
 out=[]
 for k in np.arange(2,30,2):
  ok=good&(r>=k)&(r<k+2);q=t[ok];v=val[ok]-p['orient_vlsr']
  if len(v)<16:continue
  C=np.cos(q);S=np.sin(q);z=np.linalg.lstsq(np.stack([C,S],axis=1),v,rcond=None)[0];A,B=z
  u=C@v/(C@C);speed=u/np.sin(np.radians(inc));pc=(k+1)*p['dist']*1e6/206264.806
  out.append(dict(inc=inc,radius=k+1,pc=pc,count=len(v),sectors=len(set(np.floor((q+np.pi)*12/np.pi).astype(int))),proj=u,velocity=speed,sine=B,medresid=np.median(abs(v-u*C)),period_myr=2*np.pi*pc/abs(speed)*.97779222,mas_year=abs(speed)/(4.74047*p['dist']*1e3),equiv_msun=speed**2*pc/.004300917))
 return pd.DataFrame(out)
def blur(z,w):
 return gaussian_filter(np.nan_to_num(z),w)/gaussian_filter(np.isfinite(z)*1.,w)
def aligned(d,a):
 b={}
 for k,v in a.items():
  w=3.33 if '2100' not in k else 3.07
  b[k]=map_coordinates(blur(v,w),[180-d['north']*5,180-d['east']*5],order=1,cval=np.nan)
 return b
if __name__=='__main__':
 p=param();print(p);d=inputs();c=solve(d,p);print(c.round(3).to_string(index=False))
 a=aligned(d,arrays());r,t=geometry(d['east'],d['north'],p['orient_posang'],p['orient_incl'])
 for key in ['strict_mom0','strict_mom1','broad_mom0','229_f770w','229_2100w','006_f335m','f062_5']:
  y=(d|a)[key]
  print(key,[round(np.nanmedian(y[(r>=i)&(r<i+2)]),2) for i in range(4,26,2)])
