from pathlib import Path
import requests,concurrent.futures
V=Path('vault13');V.mkdir(exist_ok=True)
def get(pair):
 n,u=pair
 try:
  p=V/n
  if p.exists():return
  with requests.get(u,timeout=70,stream=True) as r:
   print(n,r.status_code,r.headers.get('Content-Length'),flush=True)
   r.raise_for_status()
   with (V/(n+'.part')).open('wb') as f:
    for a in r.iter_content(524288):f.write(a)
   (V/(n+'.part')).rename(p)
   (V/(n+'.url')).write_text(u)
   print('ok',n,p.stat().st_size,flush=True)
 except Exception as e:print(str(e)[:135],flush=True)
def fetch(d):
 with concurrent.futures.ThreadPoolExecutor(4) as ex:list(ex.map(get,d.items()))
if __name__=='__main__':
 fetch({'de440s.bsp':'https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp','phangs':'https://archive.stsci.edu/hlsp/phangs-jwst','phangs2':'https://archive.stsci.edu/hlsps/phangs-jwst/ngc0628/','phangs3':'https://archive.stsci.edu/hlsps/phangs-jwst/'})
