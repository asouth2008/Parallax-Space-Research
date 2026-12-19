from galaxy18 import *
import requests
def initial():
 d={}
 for i,url in enumerate(['https://almascience.eso.org/almadata/lp/PHANGS/','https://almascience.nrao.edu/alma-data/lp/PHANGS','https://www.canfar.net/storage/list/phangs/RELEASES/PHANGS-ALMA','https://www.canfar.net/storage/list/phangs/MAIN/PHANGS-ALMA','https://almascience.eso.org/tap/sync','https://almascience.nrao.edu/tap/sync']):
  if 'sync' in url:url=requests.Request('GET',url,params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT DISTINCT group_ous_uid,member_ous_uid,proposal_id,target_name FROM ivoa.obscore WHERE target_name like '%1317%'")).prepare().url
  d['alma'+str(i)]=url
 return d
if __name__=='__main__':sources13.fetch(initial())
