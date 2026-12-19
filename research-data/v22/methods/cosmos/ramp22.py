"""Repeat the aperture and crowded field fits on the L2 DATA + DUMO variant."""
from skynodes import *
from native22 import check
from groups22 import groups
import os,tempfile,shutil
def ramps():
 home=Path.cwd()
 idx=['id','band','chip','late','model']
 def get():
  a=pd.read_csv('records/brick_retest.csv').melt(['id','band','chip','reliable'],var_name='model',value_name='change')
  a['late']=True
  b=pd.read_csv('records/brick_core.csv');b['reliable']=True
  return pd.concat([a,b],ignore_index=True)[idx+['change','reliable']]
 before=get()
 z=np.load('vault22/stamps.npz');delta=np.load('vault22/dumo.npz')['dumo']
 assert np.isfinite(delta).any(axis=(1,2)).all()
 with tempfile.TemporaryDirectory() as t:
  try:
   os.chdir(t)
   for k in ['vault22','records','assets']:Path(k).mkdir()
   os.symlink(home/'vault21','vault21',target_is_directory=True)
   for k in ['vault22/positions.csv','vault22/fine.csv','vault22/fine.npz','records/brick_stars.csv','assets/check22']:shutil.copy(home/k,k)
   np.savez('vault22/stamps.npz',img=z['img']+delta,dq=z['dq'])
   check();groups();after=get()
   shutil.copy(home/'records/brick_survey_neighbors.csv','records')
   groups(survey=True);survey=get()
  finally:os.chdir(home)
 a=before.merge(after,on=idx,how='outer',suffixes=('','_alt'),validate='1:1')
 a=a.merge(survey[idx+['change']].rename(columns={'change':'survey_alt'}),on=idx,how='left',validate='1:1')
 a['difference']=a.change_alt-a.change;save('brick_ramp',a)
 q=a[a.late&(a.chip==11)&a.id.isin([22,24,68])].copy()
 print(q.round(3).to_string(index=False));print('largest change',q.difference.abs().max())
 s=json.loads(Path('assets/check22').read_text());s['ramp']=compact(q);pack('check22',s)
if __name__=='__main__':ramps()
