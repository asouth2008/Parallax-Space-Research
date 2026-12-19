from pathlib import Path
import requests,concurrent.futures as cf,hashlib
from bs4 import BeautifulSoup
root=Path('motion')
def fetch(t):
 k,url=t
 try:
  r=requests.get(url,timeout=65);r.raise_for_status()
  print(k,len(r.content),r.content[:30],flush=True)
  (root/k).write_bytes(r.content);(root/(k+'.url')).write_text(url)
 except Exception as e:print(str(e)[:135],flush=True)
def run(d):
 with cf.ThreadPoolExecutor(5) as ex:list(ex.map(fetch,d.items()))
if __name__=='__main__':run({'crabpage':'https://science.nasa.gov/asset/hubble/crab-nebula-expansion-over-25-years/','paperpage':'https://academic.oup.com/mnras/article/544/1/1/8262264'})
