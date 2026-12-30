from images32 import *
def extra():
 for r in read('webb'):
  if r['dataRights']=='PUBLIC' and ('miri'in r['obs_id']) and (r['proposal_id']=='9622' and r['obs_id'][9:12]in ['007','008','009','011']or r['target_name']=='UM461' or r['target_name']=='phantom_rim_2'):
   yield camera,r['obs_id'],r['s_ra'],r['s_dec'],43
 for nm,x,y in [('maki',347.675,59.92186111111111),('luna',350.8625,56.83083333333334)]:yield get,*jw(nm,x,y)
if __name__=='__main__':
 with ThreadPoolExecutor(4)as a:list(a.map(run,extra()))
