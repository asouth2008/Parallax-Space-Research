from src12 import *
url='https://science.nasa.gov/blogs/webb/2023/02/22/webb-observes-a-globular-cluster-sparkling-with-separate-stars/'
if __name__=='__main__':
 s=BeautifulSoup((V/'m92page').read_bytes() if (V/'m92page').exists() else requests.get(url,timeout=35).content,'html.parser')
 for a in s.select('img'):
  p=a.get('src','').split('?')[0]
  if 'p23501' in p.lower():
   print(p,a.get('alt','')[:180],flush=True)
   r=requests.get(p,timeout=60)
   if r.ok:(V/p.split('/')[-1]).write_bytes(r.content)
