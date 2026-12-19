"""Run in a clean directory. CAOM dates can include planned releases."""
import json,subprocess,datetime,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def mast(field,filters,columns):
 return dict(service='Mast.Caom.Filtered',format='json',params=dict(columns=columns,filters=[dict(paramName='obs_collection',values=[field])]+[dict(paramName=k,values=v) for k,v in filters.items()]),pagesize=20000,page=1)
cols='obsid,obs_id,proposal_id,target_name,filters,t_min,t_max,t_obs_release,s_ra,s_dec,t_exptime,calib_level,instrument_name,dataproduct_type,dataRights'
def caom(field='JWST',**kw): return mast(field,kw,cols)
def roman(l,pts=None):
 q={"conditions":l,"limit":30000,"select_cols":["fileSetName","filedate","program","program_title","exposure_start_time","optical_element","detector","ra","dec","calibration_software_version","effective_exposure_time","crds_context","exposure_end_time","productLevel","exposure_type","data_release_id"],"skip_count":True}
 if pts:q.update(target=pts,radius=0.1,radius_units='arcseconds')
 return q
def fetch(item):
 k,q=item
 p=Path(k+'.json')
 r='conditions' in q
 url='https://mast.stsci.edu/search/roman/api/v0.1/search' if r else 'https://mast.stsci.edu/api/v0/invoke'
 d=json.dumps(q,separators=(',',':'))
 args=['-H','Content-Type: application/json','-d',d] if r else ['--data-urlencode','request='+d]
 try:
  subprocess.run(['curl','--max-time','140','-fsSL',url,*args,'-o',str(p)],check=True)
  j=json.loads(p.read_bytes());print(k,len(j['results' if r else 'data']),flush=True)
 except Exception as e:print(k,str(e)[:80],p.read_text()[:140] if p.exists() else '',flush=True)
if __name__=='__main__':
 tasks={
 'comet':caom(proposal_id=['13145']),
 'peg':caom(proposal_id=['7119','7196'],calib_level=[3]),
 'hst':caom('HST',proposal_id=['16916']),
 'recentjw':caom(t_obs_release=[dict(min=61392,max=61394)],calib_level=[3]),
 'recentro':caom('ROMAN',t_obs_release=[dict(min=61393,max=61394)]),
 'offset':roman([],['136.35380362 -70.06509319','55.566163 -47.218395']),
 'fresh':roman([{'exposure_start_time':'>=2026-12-18'},{'exposure_start_time':'<2026-12-20'},{'exposure_type':'WFI_IMAGE'},{'detector':'WFI01'}])}
 with ThreadPoolExecutor(5) as ex:list(ex.map(fetch,tasks.items()))
