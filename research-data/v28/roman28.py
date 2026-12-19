"""Reproject calibrated Roman detector visits onto local ICRS grids."""
from survey28 import *
import numpy as np,asdf,tempfile
from scipy.ndimage import map_coordinates
from scipy.interpolate import RectBivariateSpline
import warnings
warnings.filterwarnings('ignore')
def plane(a,tag,scale=.08):
 k=a['fileSetName'];name=k+'_cal.asdf'
 url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+name
 dest=Path('raw',tag+'.npz')
 if dest.exists():return
 try:
  with tempfile.TemporaryDirectory(dir='raw') as td:
   p=Path(td)/name
   subprocess.run(['curl','--max-time','290','-fsSL',url,'-o',str(p)],check=True)
   ra,dec=map(float,a['search_pos'].split())
   with asdf.open(p,lazy_load=True) as f:
    d=f['roman'];m=d['meta'];w=m['wcs'];ph=m['photometry'];cx,cy=map(float,w.invert(ra,dec))
    assert 0<cx<4088 and 0<cy<4088
    u=np.linspace(-750,750,31);xx,yy=np.meshgrid(u,u)
    gx,gy=w.invert(ra-xx*scale/(3600*np.cos(np.deg2rad(dec))),dec-yy*scale/3600,with_bounding_box=False)
    q=np.arange(-750,751)
    x,y=[RectBivariateSpline(u,u,t)(q,q) for t in (gx,gy)]
    v=np.asarray(d['data']);dq=np.asarray(d['dq']);valid=np.isfinite(v)&((dq&3)==0)
    z=map_coordinates(np.where(valid,v,np.nan),[y,x],order=1,cval=np.nan)*ph['conversion_megajanskys']
    mask=map_coordinates(dq,[y,x],order=0,cval=1)
    r=dict(tag=tag,id=name,url=url,sha256=sha(p),bytes=p.stat().st_size,xy=[cx,cy],ra=ra,dec=dec,scale=scale,unit='MJy/sr',context=a['crds_context'],version=a['calibration_software_version'],conv=ph['conversion_megajanskys'],sr=ph['pixel_area'],valid=float(np.isfinite(z).mean()),start=m['exposure']['start_time'].isot,end=m['exposure']['end_time'].isot,created=m['file_date'].isot,filedate=a['filedate'])
    np.savez_compressed(dest,z=z.astype('f4'),mask=mask,meta=json.dumps(r,default=float))
    print(tag,name,r['valid'],cx,cy,flush=True)
 except Exception as e:print('FAILED',tag,name,str(e)[:180],flush=True)
def jobs():
 a=json.load(open("raw/roman.json"))['results']
 for prefix,tag,filters in [('83.','o',['F158','F213','F106']),('159.','c',['F158','F213'])]:
  for band in filters:
   v=[r for r in a if r['search_pos'].startswith(prefix) and r['detector'] and r['optical_element']==band]
   for j,x in enumerate(v[:2 if tag=='o' and band!='F106' else 1]):yield x,tag+band[1:]+str(j)
if __name__=='__main__':
 with ThreadPoolExecutor(2) as ex:list(ex.map(lambda a:plane(*a),jobs()))
