import requests,concurrent.futures as cf
from pathlib import Path
from bs4 import BeautifulSoup
V=Path('vault12')
def get(name):
 url='https://people.smp.uq.edu.au/HolgerBaumgardt/globular/'+name
 try:
  r=requests.get(url,timeout=30);print(name,r.status_code,len(r.content),flush=True)
  if r.ok:
   (V/name).write_bytes(r.content);s=BeautifulSoup(r.content,'html.parser');print(name,' '.join(s.stripped_strings)[:650],[a.get('href') for a in s.find_all('a')][:9],flush=True)
 except Exception as e:print(e)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as ex:list(ex.map(get,['orbits.html','parameter.html','index.html']))
