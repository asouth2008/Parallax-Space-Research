from src12 import *
base='https://sbnarchive.psi.edu/pds4/cassini/saturn_satellite_shape_models_V1_0/'
def fetch(name):
 try:
  r=requests.get(base+name,timeout=45);print(name,r.status_code,len(r.content),flush=True)
  if r.ok:
   if name.endswith('/'):print(name,[a.get('href') for a in BeautifulSoup(r.content,'html.parser').select('a')][:26])
   else:(V/name.split('/')[-1]).write_bytes(r.content)
 except Exception as e: print(e)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as t:list(t.map(fetch,['./','data/','document/pandora_document.pdf','data/pandora/']))
