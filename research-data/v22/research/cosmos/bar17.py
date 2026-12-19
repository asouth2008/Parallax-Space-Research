from skynodes import *
from scan17 import V
import chunks16 as ch
import concurrent.futures as cf
ch.V=V
ra,dec=83.835312,-5.41957
filters=['clear-f187n','clear-f182m','clear-f210m','clear-f212n','clear-f335m','clear-f300m','f444w-f470n','f405n-f444w','clear-f480m']
def url(b):return ch.mast+'mast:JWST/product/jw01288-o001_t011_nircam_'+b+'_i2d.fits'
ch.url=url
def info(b):
 w,off,n,h,d=ch.info(b)
 print(b,off,n,h,d,w.all_world2pix(ra,dec,0),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as pool:list(pool.map(info,filters))
