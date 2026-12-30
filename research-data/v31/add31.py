from collect31 import *
def select():
 for q in json.load(open('raw/loc.json'))['results']:
  k=q['fileSetName']
  if k.startswith(('r0108412','r0108414')) and k.endswith(('wfi03_f158','wfi01_f158','wfi03_f087')) :
   yield plane,dict(q,search_pos='264.343789 73.128312'),k
def other():
 for f in ['f405n-f444w','clear-f444w']:
  yield camera,'jw01783-o003_t009_nircam_'+f,202.46538,47.20289,73
 for q in json.load(open('raw/ribbon.json'))['data']:
  if q['dataRights']=='PUBLIC' and q['obs_id'][8:12]=='o024' and q['obs_id'].endswith(('f200w','f444w')):yield camera,q['obs_id'],350.25,58.2011111111,46
if __name__=='__main__':
 with ThreadPoolExecutor(5) as e:
  from strip31 import requests
  list(e.map(run,[t for t in [(camera,*j) for j in list(requests())[:6]] if 'wht' not in json.load(open('raw/'+t[1]+'.meta'))]+list(other())+list(select())))
