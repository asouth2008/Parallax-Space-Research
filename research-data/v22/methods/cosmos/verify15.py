"""Offline replay from the saved planes, channel and catalog tables."""
import pandas as pd, sqlite3, io
from binary15 import reduce,dual,infrared
import volume15,connect15,rings15,ifu15,mir15,colors15
t,ims=reduce()
d={**t,**dual(ims),**infrared(ims),**connect15.match(),**rings15.compute(),**ifu15.bins(),**mir15.join()[0]}
d['red_webb']=colors15.follow()[0]
d['volume']=volume15.universe()
d['n300_depth']=volume15.scenario(d['volume'])
d['light_ruler']=connect15.clock()
import sensitivity15
d.update(sensitivity15.check(ims)[0])
for k,a in d.items():
 print('checking',k,len(a),flush=True)
 pd.testing.assert_frame_equal(pd.read_csv('records/'+k+'.csv'),pd.read_csv(io.StringIO(a.to_csv(index=False))),check_dtype=False,atol=1e-6,rtol=1e-6)
db=sqlite3.connect('file:sky.sqlite?mode=ro',uri=True)
for k in ['local_tides','ulx_history','rotation_environment','red_sources']:
 n=db.execute('select count(*) from '+k).fetchone()[0]
 print(k,n)
 assert n>0
assert db.execute('pragma quick_check').fetchone()==('ok',)
print('Offline measurement replay passed')
