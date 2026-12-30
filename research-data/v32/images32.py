"""Part of the Dec 30 UTC snapshot. Positive-right pixel x is west, positive-down y south."""
from fetch32 import *
from strip31 import camera
from cut29 import plane
def read(label):
 a=json.load(open('raw/'+label+'.json'));return a.get('results',a.get('data'))
def echoes():
 for r in read('webb'):
  if r['proposal_id']=='8527'and r['dataRights']=='PUBLIC':
   yield camera,r['obs_id'],r['s_ra'],r['s_dec'],43
def uds():
 for r in read('uds'):
  if r['dataRights']!='PUBLIC':continue
  if (r['proposal_id']=='7814' or (r['proposal_id']=='1837' and r['filters'] in ['F090W','F115W','F200W','F277W','F356W','F444W'])) and '-o00'in r['obs_id']:
   yield camera,r['obs_id'],34.3997,-5.195,12
 for r in read('loc'):
  if r['fileSetName'] in ('r0140001061001002006_0001_wfi15_f146','r0140001062001002006_0002_wfi11_f146','r0140001063001001027_0002_wfi01_f146'):
   yield plane,dict(r,search_pos='34.3997 -5.195'),r['fileSetName']
def lenses():
 for r in read('webb'):
  if r['dataRights']=='PUBLIC'and r['proposal_id']in ['12581','7763','11532']:
   yield camera,r['obs_id'],r['s_ra'],r['s_dec'],31,False
def other():
 for r in [q for q in read('roman') if q['exposure_start_time']>='2026-12-29' and q['detector']=='WFI09'][::4]:
  yield plane,dict(r,search_pos=str(r['ra'])+' '+str(r['dec'])),r['fileSetName']
 for tail in ['cube','mom0']:
  yield get,'paws-'+tail+'.gz','https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/paws-pdbi+30m-12co10-1as-'+tail+'.fits.gz',[],360
def run(t):
 try:t[0](*t[1:])
 except Exception as e:print('FAILED',str(e)[:150],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4)as a,ThreadPoolExecutor(4)as b,ThreadPoolExecutor(3)as c:
  p=a.map(run,echoes());q=b.map(run,uds());r=c.map(run,[*other(),*lenses()]);list(p);list(q);list(r)
