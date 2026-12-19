from pathlib import Path
import json,base64,pandas as pd
def get(k):return json.loads(Path('assets/'+k).read_text())
def unpack(k,data):
 p=Path(k);p.parent.mkdir(exist_ok=True);d=base64.b64decode(data.split(',',1)[1])
 if p.exists():assert p.read_bytes()==d,p
 else:p.write_bytes(d)
echo=get('echo87')
unpack('flash/SN.jpg',echo['w']);unpack('flash/hseq.jpg',echo['h'])
for stamp,frame in get('sunspots')['frames'].items():unpack('sol/'+frame['file'],get('sun'+stamp))
for i,name in [(112,'2013fa'),(262,'1994M'),(272,'2007sw')]:
 for k in ['dss','pan']:unpack('flash/'+name+'-'+k+'.jpg',get('host'+str(i))[k])
