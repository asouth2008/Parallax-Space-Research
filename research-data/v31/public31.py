"""Check CAOM public observation dates by exact Roman IDs."""
from fetch31 import *
from astropy.time import Time
def public():
 out=Path('out')
 ids=sorted(set(r['id'].split('_cal.')[0].split('_cat.')[0] for n in ['products','forecast'] for r in csv.DictReader(open(out/(n+'.csv')))if r['id'].startswith('r0')))
 q=dict(service='Mast.Caom.Filtered',format='json',params=dict(columns='obs_id,t_min,t_max,t_obs_release,proposal_id,filters,dataRights',filters=[dict(paramName='obs_collection',values=['ROMAN']),dict(paramName='obs_id',values=ids)]),pagesize=10000,page=1)
 x=get('public31.json',mast,['--data-urlencode','request='+json.dumps(q,separators=(',',':'))])
 rows=json.load(open(x))['data']
 with open(out/'public.csv','w') as f:
  w=csv.writer(f);w.writerow(['id','release','rights'])
  for r in sorted(rows,key=lambda r:r['obs_id']):w.writerow([r['obs_id'],Time(r['t_obs_release'],format='mjd').isot,r['dataRights']])
 print(len(ids),len(rows))
if __name__=='__main__':public()
