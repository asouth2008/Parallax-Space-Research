"""Combine the v23 measurements with metadata and check the published selection."""
from pathlib import Path
import json, hashlib
import numpy as np
from controls23 import compare, crosscheck


def test_polygon(text, points):
    v=np.array(text.split()[2:],float).reshape(-1,2)
    result={}
    for name,(ra,dec) in zip(['Brick 68','Brick 24','B 452'],points):
        u=(v-[ra,dec])*[np.cos(np.deg2rad(dec)),1]
        edge=np.roll(u,-1,axis=0)-u
        signed=(u[:,0]*edge[:,1]-u[:,1]*edge[:,0])/np.linalg.norm(edge,axis=1)
        if min(signed)>=0 or max(signed)<=0:
            result[name]=round(float(min(abs(signed))*3600),2)
    return result


def assemble():
    data=json.load(open('analysis23.json'))
    data.update(json.loads(Path(__file__).with_name('context23.json').read_text()))
    data['shapes']=json.load(open('shapes23.json'))
    data['stellar']['control']=crosscheck(data['stellar'])
    data['roman']=json.load(open('roman23.json'))
    data['roman']['standardized']=compare(data['roman'])
    data['window']=sorted(json.load(open('fresh.json'))['data'],key=lambda x:x['obs_id'])
    data['brick']=sorted(json.load(open('brick.json'))['results'],key=lambda x:x['fileSetName'])
    for row in data['brick']+data['nearSeptember']:
        row['marginArcsec']=test_polygon(row['s_region'],data['positions'])
    assert all(not x['marginArcsec'] for x in data['nearSeptember'])
    assert all(x['marginArcsec'] for x in data['brick'])
    assert len(data['images'])==13
    assert len(data['roman']['catalogs'])==4
    data['checks']={n:hashlib.sha256(Path(n).read_bytes()).hexdigest()
                    for n in ['fresh.json','ngc.json','romfresh.json','brick.json','gaia.csv','h399.json','h3.json']}
    sample=json.load(open('romfresh.json'))['results']
    data['roman']['sample']={'n':len(sample),'programs':sorted(set(v['program'] for v in sample)),
        'dates':sorted(set(v['exposure_start_time'][:10] for v in sample))}
    Path('evidence23').write_text(json.dumps(data,ensure_ascii=False,allow_nan=False,
                                              separators=(',',':'),sort_keys=True))

if __name__=='__main__':
    assemble()
