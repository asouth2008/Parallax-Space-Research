"""Visual screening contact sheets. Photometry requires separate weight tests."""
from fields31 import *
def look():
 rows={}
 for p in sorted(R.glob('jw*.meta')):
  d=json.loads(p.read_text());k=p.stem
  if 'sci'not in d:continue
  t=k[2:7]+'.'+k[10:12]+'.'+k[-4:]
  a=sw(p,n=110 if k.startswith(('jw01837','jw07814'))else 310,wt='wht'in d)[0]
  rows[t]=a
 for i in range(0,len(rows),12):grid(dict(list(rows.items())[i:i+12]),'views%d.jpg'%i,180,4)
 near={}
 for p in sorted(R.glob('r01*.npz')):
  k=p.stem;tag=k[2:6]+'.'+k[21:25]+k[-4:]
  near[tag]=cal(k,200 if k.startswith('r014000106')else 570,False)
 if near:grid(near,'south.jpg',262,3)
 for p in sorted(R.glob('uds-*.fits')):
  v,h=fits.getdata(p,header=True);w=WCS(h);x,y=map(float,w.world_to_pixel_values(34.3997,-5.195));print(p.name,x,y,h.get('BUNIT'),h.get('EXPSTART'),h.get('EXPEND'))
  near[p.stem[:12]]=v[int(y)-85:int(y)+86,int(x)-85:int(x)+86]
 if len(near)>3:grid({k:v for k,v in near.items()if k.startswith('uds')},'wfc.jpg',236,2)
if __name__=='__main__':look()
