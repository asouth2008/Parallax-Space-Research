from survey28 import *
def program(p):
 q=dict(service='Mast.Caom.Filtered',format='json',params=dict(columns='obs_id,obsid,proposal_id,instrument_name,filters,t_min,t_max,t_obs_release,dataRights,calib_level,s_ra,s_dec,target_name,s_region',filters=[dict(paramName='obs_collection',values=['JWST']),dict(paramName='proposal_id',values=[p]),dict(paramName='calib_level',values=[3])]),page=1,pagesize=10000)
 return p+'.json',mast,['--data-urlencode','request='+json.dumps(q)]
def cam(k,ra,dec,r):
 from astropy.io import fits
 from astropy.wcs import WCS
 import numpy as np,warnings
 warnings.filterwarnings('ignore')
 name=k+'_i2d.fits';u='https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name='+name
 try:
  def part(n,l,h):return get(k+n,u,['-r',f'{l}-{h-1}','--max-filesize',str(h-l)])
  p=part('.hdr',0,57600)
  f=fits.open(p);a=f[1];h=f[0].header;w=WCS(a.header)
  x,y=map(float,w.world_to_pixel_values(ra,dec))
  assert 0<x<a.shape[1] and 0<y<a.shape[0] and a.name=='SCI' and a.header['BITPIX']==-32
  n=int(np.ceil(r/(w.proj_plane_pixel_scales()[0].value*3600)))
  lo=max(0,int(y)-n);hi=min(a.shape[0],int(y)+n+1)
  l=a.fileinfo()['datLoc']+lo*a.shape[1]*4;b=l+(hi-lo)*a.shape[1]*4
  s=part('.sci',l,b)
  meta=dict(id=name,url=u,sha256=sha(s),head=sha(p),headerBytes=57600,byte0=l,byte1=b,y0=lo,y1=hi,start=h['DATE-BEG'],end=h['DATE-END'],created=h['DATE'],context=h['CRDS_CTX'],version=h['CAL_VER'],unit=a.header['BUNIT'],ra=ra,dec=dec,xy=[x,y])
  Path('raw/'+k+'.meta').write_text(json.dumps(meta))
 except Exception as e:print('failed',k,str(e)[:100],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:
  for p in ['1256','1192','1288']:pool.submit(get,*program(p))
  for b in ['f444w-f470n','clear-f187n']:pool.submit(cam,'jw02731-o001_t017_nircam_'+b,159.213,-58.624,40)
