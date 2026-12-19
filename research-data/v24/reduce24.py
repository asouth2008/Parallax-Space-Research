"""Run from a fresh working directory after fetch24.sh. Offsets in arcsec, ICRS."""
import numpy as np, asdf, glob, json, os, hashlib
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import map_coordinates
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from PIL import Image
os.makedirs('grids',exist_ok=True)
os.makedirs('out',exist_ok=True)
fields={'Pair':['r0108906043',180.47054,-18.8768,0.12,1401],
 'Bridge':['r0108906044',202.49829,47.26614,0.12,1201],
 'Core':['r0108906045',84.6764,-69.1008,0.11,1101],
 'Standard':['r01009',53.1370324,-27.8634377,0.055,301],
 'Polar':['jw09294',26.64893752,49.24523826,0.055,401],
 'Spiral':['jw08564',24.17616,15.75293,0.11,891]}
meta={}
for p in sorted(glob.glob('raw/*.fits')+glob.glob('raw/*.asdf')):
 name=os.path.basename(p)
 if name.startswith('r01098'):continue
 tag=next((k for k,v in fields.items() if name.startswith(v[0])),'Bridge')
 _,ra,dec,step,N=fields[tag]
 j,i=np.indices((N,N)); center=(N-1)/2
 def sky(i,j):return ra-(i-center)*step/(3600*np.cos(np.deg2rad(dec))),dec-(j-center)*step/3600
 if p.endswith('.asdf'):
  f=asdf.open(p,memmap=True);d=f['roman'];m=d['meta'];w=m['wcs']; inv=w.invert; forward=w
  ph=m['photometry'];conv=ph['conversion_megajanskys'];pix=ph['pixel_area']
  filt=name.split('_')[3].upper();im=d['data'];err=d['err'];dq=d['dq']
  rec=dict(start=m['exposure']['start_time'].isot,end=m['exposure']['end_time'].isot,created=m['file_date'].isot,conv=conv,convErr=ph['conversion_megajanskys_uncertainty'])
 else:
  f=fits.open(p);h=f[0].header; a=f['SCI'];w=WCS(a.header);inv=w.world_to_pixel_values;forward=w.pixel_to_world_values
  filt=h['FILTER'];im=a.data;err=f['ERR'].data;dq=np.where(f['WHT'].data>0,0,1)
  assert a.header['BUNIT']=='MJy/sr'
  conv=1.;pix=a.header['PIXAR_SR'];rec=dict(start=h['DATE-BEG'],end=h['DATE-END'],created=h['DATE'],context=h['CRDS_CTX'],pipeline=h['CAL_VER'],nominal=[h['TARG_RA'],h['TARG_DEC']],targetXY=list(map(float,inv(h['TARG_RA'],h['TARG_DEC']))))
 key=tag+filt
 q=np.linspace(0,N-1,N//20+2);u,v=np.meshgrid(q,q)
 x,y=[RectBivariateSpline(q,q,t)(np.arange(N),np.arange(N)) for t in inv(*sky(u,v))]
 sample=np.s_[7::31,11::31]
 aa,bb=forward(x[sample],y[sample]);cc,dd=sky(i[sample],j[sample])
 residual=3600*np.nanmax(np.hypot((aa-cc)*np.cos(np.deg2rad(dec)),bb-dd))
 def interp(a,order=1,cval=np.nan):return map_coordinates(a,[y,x],order=order,cval=cval)
 valid=np.isfinite(im)&np.isfinite(err)&((np.asarray(dq)&3)==0)
 z=interp(np.where(valid,im,np.nan))*conv
 flag=interp(np.asarray(dq),0,1)
 rec.update(field=tag,band=filt,id=name,center=[ra,dec],grid=N,step=step,shape=list(im.shape),sr=pix,xy=list(map(float,inv(ra,dec))),gridClosureArcsec=residual,usable=float(np.isfinite(z).mean()))
 meta[key]=rec
 np.savez('grids/'+key+'.npz',z=z,flag=flag,e=interp(np.asarray(err,np.float32))*conv)
 print(key,'%.6f %.3f'% (residual,rec['usable']),np.nanpercentile(z,[1,50,99,99.95]),flush=True)
 f.close()
json.dump(meta,open('out/grid.json','w'),indent=1,default=float)
