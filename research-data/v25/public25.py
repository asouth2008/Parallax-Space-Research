import json,subprocess
from pathlib import Path
a=json.load(open('sites.json'))['results']
ids=[r['fileSetName'] for r in a if r['detector'] and r['program'] in (1097,1098,1084,1089) and r['exposure_type']=='WFI_IMAGE']
for j in range(0,len(ids),225):
 q=dict(service='Mast.Caom.Filtered',format='json',params=dict(columns='obs_id,t_min,t_max,t_obs_release,proposal_id,filters',filters=[dict(paramName='obs_collection',values=['ROMAN']),dict(paramName='obs_id',values=ids[j:j+225])]),pagesize=10000,page=1)
 out=f'public{j}.json'
 subprocess.run(['curl','--max-time','125','-fsSL','https://mast.stsci.edu/api/v0/invoke','--data-urlencode','request='+json.dumps(q,separators=(',',':')),'-o',out],check=True)
 print(out,len(json.load(open(out))['data']),flush=True)
