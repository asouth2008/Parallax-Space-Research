"""Create a deterministic atlas graph, view transforms, image assets and product inventory."""
from knots28 import *
from spatial28 import spatial,roman
from more28 import more
from optical28 import targets
from astropy.coordinates import SkyCoord
def writepic(name,im,n):
 thumb(im,n).save(out/'figures'/(name+'.jpg'),quality=87,optimize=True,subsampling=0)
def render():
 def combo(names,nm,N=620,crop=np.s_[:,:]):
  a,b,c=[stretch(plane(k)[crop],.048) for k in names.split()]
  writepic(nm,color(a,b,c),N)
 combo('oj470 oj212 oj162','finger',820)
 sl=np.s_[650:1051,650:1051]
 combo('oj182 oj162 oj162','core',401,sl)
 combo('oj470 oj212 oj162','gas',401,sl)
 combo('cj470 cj187 cj187','pillar')
 combo('c2130 c1580 c1580','pillarIR',480)
 for name in ['o1581','o2130','oj162','oj182','oj212']:
  a=plane(name)[sl];v=stretch(a,.035);m=~np.isfinite(a)
  writepic(name,color(v+m*.2,v+m*.11,v+m*.22),401)
 t=np.load('raw/optical.npz')
 for key in ['LS','PS']:
  a,b,c=[t[key+j] for j in ('grz' if key=='LS' else 'gri')]
  writepic(key,color(*[stretch(p,.12) for p in [c,b,a]]),361)
 a=fits.getdata('raw/abell.fits')
 writepic('abell',color(*[stretch(np.flipud(p),.06) for p in a[::-1]]),400)
 p=stretch(np.flipud(fits.getdata('raw/oriy.fits')))
 writepic('opt',color(p,p,p),330)
def atlas(c):
 j=json.load(open(out/'jovian.json'));o=json.load(open(out/'knots.json'));g=json.load(open(out/'groups.json'))
 # Store original distance conventions and shared identity separately from scenario values.
 sky=[]
 def place(name,zone,ra,dec,pc,i):
  b=SkyCoord(ra,dec,unit='deg').galactic
  sky.append(dict(name=name,zone=zone,ra=ra,dec=dec,pc=pc,seconds=pc*102927125.054,source='path28',idx=i,l=b.l.deg,b=b.b.deg))
 s=j['star'];place('Control '+s['source_id'],2,float(s['ra']),float(s['dec']),float(s['d']),1)
 p=np.array([float(r['d']) for r in o['anchors']]);o['field']=np.percentile(p,[16,50,84]).tolist()
 for i,x,y in c.execute("select id,ra,dec from orion_geometry where id in ('10','11','12') order by id"):
  place('Orion knot '+i,2,x,y,414,int(i))
 entities=[['jup','Jupiter','tour:5','Horizons 599','ephemeris at reception','jovian'],['qso','J114356.35+025954.7','tour:20','Gaia DR3 '+j['gaiaid'],'ICRS fixed, Planck18','jovian'],['ctrl','Field star','path28:1','Gaia DR3 '+s['source_id'],'DR3 epoch 2016, PM to 2027.93','jovian'],['ato','J0146+4914','field27:117','field24:98','same GO 9294 target, two distance estimates','stars'],['m31','Andromeda','tour:17','M31','Galactocentric relative vector','groups'],['ori','Orion fingers',None,'GO 1256','ICRS tangent plane, depths unknown','knots'],['mw','Milky Way',None,'Galactic center','relative orbit origin','groups']]
 for i in range(10,13):entities.append(['k'+str(i),'Knot '+str(i),'path28:'+str(i),'orion_geometry:'+str(i),'Bally J2000, trial epoch 2013','knots'])
 edges=[['jup','qso','crosses direction','contacts','limb28','Geometric silhouette on 2027-12-07'],['ctrl','qso','nearby on sky','optical','limb28','Different distances and light times'],['jup','ctrl','misses direction','contacts','limb28','Negative control'],['qso','qso','redshift alternatives','lines','limb28','SDSS DR17 versus flagged QSOC'],['ori','ori','field distance sensitivity','anchors','knots28','Gaia field selection, no membership'],['k11','k12','projected approach','closest','knots28','Test matched GO 7782 morphology'],['m31','mw','angular momentum','gravity','gravity28','Compare inward passages through 300 kpc'],['ato','ato','two studies','time_atlas27','scope27','Distance conventions differ']]
 for i in range(10,13):edges.append(['k'+str(i),'ori','on image plane','registration','knots28','No secure Roman motion'])
 return dict(j=j,o=o,g=g,sky=sky,entities=entities,edges=edges)
def inventory():
 rows=[]
 for p in sorted(Path('raw').glob('*.meta')):
  r=json.loads(p.read_text());r['type']='Webb SCI strip';rows.append(r)
 for p in sorted(Path('raw').glob('?[12]*.npz')):
  r=json.loads(str(np.load(p)['meta']));r['type']='Roman CAL';rows.append(r)
 jobs=[*survey(),*more(),*targets(),roman(),spatial('JWST','ori',83.80565,-5.34855),spatial('JWST','car',159.213,-58.624),('abell.fits','https://www.legacysurvey.org/viewer/fits-cutout?ra=51.9&dec=-52.55&layer=ls-dr10&pixscale=0.45&size=480&bands=grz')]
 for name,url,*a in jobs:
  if name.split('.')[0] not in 'orion qso bally earth palma green denver wide wideg wider widei crf qsoc roman ori-JWST car-JWST oriy abell ps orips'.split() or name in ('abell.json','qso.json','qso.fits','orion.json'):continue
  p=Path('raw')/name
  rows.append(dict(id=name,type='snapshot',url=url,post=a[0] if a else [],sha256=sha(p),bytes=p.stat().st_size))
 rows.sort(key=lambda r:r['id'])
 return rows
def prepare():
 render()
 d=atlas(db(sys.argv[1]));prod=inventory()
 dump('evidence28',d)
 fields=list(dict.fromkeys(k for row in prod for k in row))
 table('products.csv',[{k:json.dumps(r[k]) if isinstance(r.get(k),list) else r.get(k) for k in fields} for r in prod])
 def val(k,v):
  if not v:return None
  if k in ('source_id','product','id','obs','pair','program','target'):return v
  try:return float(v)
  except:return v
 rows={p.stem:[{k:val(k,v) for k,v in r.items()} for r in csv.DictReader(p.open())] for p in sorted(out.glob('*.csv'))}
 dump('inventory28',rows)
 print('inventory',[(n,len(v)) for n,v in rows.items()])
if __name__=='__main__':prepare()
