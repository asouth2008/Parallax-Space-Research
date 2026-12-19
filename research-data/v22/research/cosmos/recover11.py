from pathlib import Path
import requests,csv,concurrent.futures as cf,hashlib,time,os
P=Path('probe');P.mkdir(exist_ok=True)
def pull(t):
 url,name=t
 p=P/name
 if p.exists():return
 for i in range(2):
  try:
   with requests.get(url,timeout=120,stream=True) as r:
    r.raise_for_status()
    with open(str(p)+'.part','wb') as f:
     for block in r.iter_content(524288):f.write(block)
   if p.suffix=='.fits':assert Path(str(p)+'.part').open('rb').read(6)==b'SIMPLE'
   Path(str(p)+'.part').replace(p);print(p.name,p.stat().st_size,flush=True);return
  except Exception as e:
   print(name,str(e)[:110],flush=True)
   if '404' in str(e):break
def requests11():
 import pandas as pd
 t=pd.read_csv('records/spectral_audit.csv')
 s=t[t.eligible & (t.ha_um>5.10)].sort_values('ha_um',ascending=False)
 for nm in s.Unique_ID:
  tier,n=nm.rsplit('_',1)
  for band,dim in [('f290lp-g395m','x1d'),('f290lp-g395m','s2d'),('clear-prism','x1d')]:
   name='hlsp_jades_jwst_nirspec_%s-%08d_%s_v1.0_%s.fits'%(tier,int(n),band,dim)
   yield 'https://jades.herts.ac.uk/DR4/%s/spectra/%s/%s/%s'%(tier[:7],band,tier,name),name
def roman11():
 table=list(csv.DictReader(open('records/manifest.csv')))
 for i in [367,371,412,413]:
  row=table[i];yield tuple(row[k].replace('cat.parquet','coadd.asdf') for k in ['download','name'])
if __name__=='__main__':
 with cf.ThreadPoolExecutor(6) as a,cf.ThreadPoolExecutor(2) as b:
  u=[a.submit(pull,x) for x in requests11()];v=[b.submit(pull,x) for x in roman11()]
