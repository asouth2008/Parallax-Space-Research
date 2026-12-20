from fetch30 import *
from cut29 import plane
def pick():
 for a in json.load(open(R/'inventory.json'))['results']:
  if a['program']==1089 and abs(a['ra']-180.4166)<.001:yield dict(a,search_pos='180.437 -18.591')
if __name__=='__main__':
 with ThreadPoolExecutor(4) as e:list(e.map(lambda a:plane(a,'a'+a['optical_element'][1:],.25),pick()))
