from catalog22 import *
import json
def inputs():
 t=next(iter(json.load(open(V/'merger.json'))['events'].values()))
 f={a['detector']+'.h5':a['url'] for a in t['strain'] if a['format']=='hdf5' and a['duration']==32 and a['sampling_rate']==4096}
 f.update({a['name']:a['download_url'] for a in json.load(open(V/'frbs.json')) if a['name'] in ['FRBs_base.csv','FRB_pulses.csv','FRB20220610A.json']})
 return f
if __name__=='__main__':print(inputs(),flush=True);sources13.fetch(inputs())
