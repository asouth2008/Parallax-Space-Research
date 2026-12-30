from collect31 import *
pts=['34.4 -5.2','34.5 -5.23','34.33 -5.16','34.4575 -5.175','34.65 -5.25','34.265 -5.26']
def deep():
 get(*roman('uds',[{'program':1400}],pts))
 a=json.load(open('raw/uds.json'))['results']
 for p in pts:
  v=[j for j in a if j['search_pos']==p and j['detector']]
  print(p,len(v),sorted(set(q['optical_element'] for q in v)))
  get(*jw('uds'+str(pts.index(p)),*map(float,p.split())))
def uds():
 a=[j for j in json.load(open('raw/uds.json'))['results'] if j['search_pos']==pts[0] and j['detector']]
 jobs=[(plane,a[i],'uds'+str(i)) for i in [0,1,3,5,7,9,13]]
 list(ThreadPoolExecutor(3).map(run,jobs))
def jwuds():
 jobs=[(camera,r['obs_id'],34.4,-5.2,38)for r in json.load(open('raw/uds0.json'))['data'] if r['dataRights']=='PUBLIC' and r['obs_id'].startswith('jw01837-o0') and r['obs_id'].endswith(('f200w','f444w','f090w'))]
 list(ThreadPoolExecutor(3).map(run,jobs))
if __name__=='__main__':deep();uds();jwuds()
