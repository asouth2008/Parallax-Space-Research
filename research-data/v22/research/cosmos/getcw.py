from newbands import *
from astropy.io import fits
import sys
def pull(r):
 name=r['obs_id'];url=mast(r);p=P/(name+'.sci')
 if p.exists():return
 try:
  with requests.get(url,stream=True,timeout=240) as response:
   response.raise_for_status()
   raw=response.raw;print(name,response.headers.get('Content-Length'),flush=True)
   with open(str(p)+'.part','wb') as f:
    for i in range(2):
     data=b''
     while True:
      block=raw.read(2880);assert len(block)==2880 and len(data)<500000
      data+=block;f.write(block)
      if any(block[m:m+8]==b'END     ' for m in range(0,2880,80)):break
     h=fits.Header.fromstring(data)
    assert h['EXTNAME']=='SCI'
    n=h['NAXIS1']*h['NAXIS2']*abs(h['BITPIX'])//8
    print(name,'science',n,h['BUNIT'],flush=True);assert n<700000000
    n=((n+2879)//2880)*2880
    while n:
     b=raw.read(min(n,512*1024));assert b;f.write(b);n-=len(b)
   os.rename(str(p)+'.part',p);Path(str(p)+'.url').write_text(url);print('ok',name,flush=True)
 except Exception as e:print(name,type(e).__name__,str(e)[:200],flush=True)
if __name__=='__main__':
 sel=[r for r in Table.read(P/'cw.ecsv') if r['proposal_id']=='1727' and r['obs_id'][9:12] in ('058','056','093','156','091','054') and r['filters'] in (sys.argv[1:] or ['F277W'])]
 print(len(sel),flush=True)
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(pull,sel))
