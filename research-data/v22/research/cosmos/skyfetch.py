import requests,pathlib,concurrent.futures as ft
from pathlib import Path
def fetch(t):
 key,url=t;dest=Path('sky/'+key)
 try:
  r=requests.get(url,timeout=55);print(key,r.status_code,len(r.content),r.content[:35],flush=True);r.raise_for_status()
  dest.write_bytes(r.content);Path(str(dest)+'.url').write_text(url)
 except Exception as e:print(key,str(e)[:120],flush=True)
def many(q):
 with ft.ThreadPoolExecutor(6) as ex:list(ex.map(fetch,q.items()))
if __name__=='__main__':
 root='https://astroweb.case.edu/SPARC/'
 many({'ref.pdf':'https://arxiv.org/pdf/2305.06377','ref.jpg':'https://cdn.esahubble.org/archives/images/large/heic1525a.jpg','spark':root,'rot.zip':root+'Rotmod_LTG.zip','ltg':root+'SPARC_Lelli2016c.mrt','zen':'https://zenodo.org/api/records/16284118','sptsv':'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/152/157&-out.max=10000','refdata':'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/948/93&-out.max=10000','refH':'https://archive.stsci.edu/missions/hlsp/frontier/macs1149/models/cats/v4/','sny':'https://arxiv.org/pdf/2305.06367'})
