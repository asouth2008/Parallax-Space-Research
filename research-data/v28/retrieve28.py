"""From empty cwd refetch pinned products. Moving archives can change. Verify before interpreting."""
from survey28 import *
from webb28 import cam
from roman28 import plane
here=Path(__file__).resolve().parent
rows=list(csv.DictReader((here/'products.csv').open()))
if __name__=='__main__':
 Path('raw').mkdir(exist_ok=False)
 Path('out').mkdir(exist_ok=False)
 for r in rows:
  if r['type']!='snapshot':continue
  post=json.loads(r['post'])
  assert not post or post[:1]==['--data-urlencode'] or post[:3]==['-H','Content-Type: application/json','-d']
  p=get(r['id'],r['url'],post)
  assert p is not None
  if sha(p)!=r['sha256']:print('Live snapshot differs',p)
 data=json.load(open('raw/roman.json'))['results']
 for r in rows:
  if r['type']=='snapshot':continue
  if r['type']=='Webb SCI strip':
   name=r['id'].removesuffix('_i2d.fits')
   cam(name,float(r['ra']),float(r['dec']),39 if name.startswith('jw01256') else 40)
   m=json.load(open('raw/'+name+'.meta'))
   assert m['head']==r['head']
  else:
   import numpy as np
   item=next(x for x in data if x['fileSetName']+'_cal.asdf'==r['id'])
   plane(item,r['tag'])
   m=json.loads(str(np.load('raw/'+r['tag']+'.npz')['meta']))
  assert m['sha256']==r['sha256'],('Recalibration or transfer mismatch',r['id'])
