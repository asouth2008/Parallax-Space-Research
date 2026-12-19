from get26 import *
from sweep26 import fetch,caom
from scipy.ndimage import map_coordinates
from scipy.interpolate import RectBivariateSpline
import asdf
fields={'314.55 43.79':'gulf','312.83 44.266':'west'}
rows=json.load(open('cygnus.json'))['results']
def grab(inp):
 a,kind=inp
 k=a['fileSetName'];name=k+kind
 url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+name
 p=Path('raw',name)
 try:
  get(url,p)
  if kind.endswith('asdf'):
   ra,dec=map(float,a['search_pos'].split())
   with asdf.open(p,lazy_load=True) as f:
    d=f['roman'];m=d['meta'];w=m['wcs'];ph=m['photometry'];cx,cy=map(float,w.invert(ra,dec))
    assert 0<cx<4088 and 0<cy<4088
    u=np.linspace(-800,800,41);xx,yy=np.meshgrid(u,u)
    gx,gy=w.invert(ra-xx*.11/(3600*np.cos(np.deg2rad(dec))),dec-yy*.11/3600,with_bounding_box=False)
    q=np.arange(-800,801)
    x,y=[RectBivariateSpline(u,u,t)(q,q) for t in (gx,gy)]
    v=np.asarray(d['data']);dq=np.asarray(d['dq']);valid=np.isfinite(v)&((dq&3)==0)
    z=map_coordinates(np.where(valid,v,np.nan),[y,x],order=1,cval=np.nan)*ph['conversion_megajanskys']
    mask=map_coordinates(dq,[y,x],order=0,cval=1)
    r=dict(id=name,url=url,sha256=digest(p),bytes=p.stat().st_size,xy=[cx,cy],conv=ph['conversion_megajanskys'],sr=ph['pixel_area'],valid=float(np.isfinite(z).mean()),start=m['exposure']['start_time'].isot,end=m['exposure']['end_time'].isot,created=m['file_date'].isot)
    np.savez(Path('raw',k+'.npz'),z=z.astype('f4'),mask=mask,meta=json.dumps(r,default=float))
    print(name,r['valid'],flush=True)
  else:print(name,p.stat().st_size,flush=True)
 except Exception as e:print('FAILED',name,str(e)[:160],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:
  pool.submit(fetch,('romca',caom('ROMAN',obs_id=[a['fileSetName'] for a in rows])))
  list(pool.map(grab,[(a,'_cat.parquet') for a in rows]+[(a,'_cal.asdf') for a in rows if a['search_pos'] in fields]))
