from newbands import *
from astropy.io import fits
from astropy.wcs import WCS
import warnings,json,numpy as np,sys
warnings.filterwarnings('ignore')
D=Path('cal10');D.mkdir(exist_ok=True)
names=[[v['expname'] for v in json.loads(f.read_text())['products'][0]['members']] for f in sorted(P.glob('*asn.json'))]
def fetchcal(name):
 p=D/(name+'.hdr');url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/'+name
 if p.exists():return
 try:
  with requests.get(url,stream=True,timeout=75) as response:
   response.raise_for_status()
   raw=response.raw;total=b''
   for i in range(2):
    data=b''
    while True:
     block=raw.read(2880);assert len(block)==2880 and len(data)<500000
     data+=block
     if any(block[m:m+8]==b'END     ' for m in range(0,2880,80)):break
    h=fits.Header.fromstring(data);total+=data
   assert h['EXTNAME']=='SCI'
   w=WCS(h)
   pos=w.all_world2pix([[150.061800,2.213634],[150.092644,2.215499]],0,quiet=True)
   print(name,np.round(pos).astype(int).tolist(),flush=True)
   if any((min(x,y)>20 and max(x,y)<2028) for x,y in pos):
    n=h['NAXIS1']*h['NAXIS2']*abs(h['BITPIX'])//8
    assert n==16777216
    block=raw.read(((n+2879)//2880)*2880);assert len(block)>=n
    (D/(name+'.sci')).write_bytes(total+block)
   p.write_bytes(total)
 except Exception as ex:print('err',name,str(ex)[:120],flush=True)
def get(q):
 with cf.ThreadPoolExecutor(6) as pool:list(pool.map(fetchcal,q))
if __name__=='__main__':get([n[i] for n in names for i in (range(8) if len(n)==32 else list(range(8))+list(range(24,192,24)))])
