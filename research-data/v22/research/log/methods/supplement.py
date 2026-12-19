import csv,sqlite3,os,hashlib
from astropy.coordinates import SkyCoord
from astropy.table import Table
db=sqlite3.connect('log/atlas.sqlite')
with open('log/motion.csv','w') as f:
 w=csv.writer(f);w.writerow(['tracer','id','ra_deg_J2000','dec_deg_J2000','shift_arcsec','tangential_kms','pa_deg','source'])
 for i,l in enumerate(open('knots')):
  s=l.replace("[Fe II]","FeII").split();s=s[1:] if i in (0,11) else s
  a=SkyCoord('05h35m'+s[1]+'s -05d'+s[2].replace(':','m')+'s')
  w.writerow(['H2' if i<11 else '[Fe II]',s[0],a.ra.deg,a.dec.deg,s[3],s[4],s[5] if s[5]!='-' else '', 'https://arxiv.org/pdf/1502.04711'])
for table in ['gravity','chemistry','motion','contrast']:
 with open('log/'+table+'.csv') as f:
  r=csv.reader(f);cols=next(r);db.execute('drop table if exists '+table);db.execute('create table '+table+'('+','.join('"'+c+'" '+('REAL' if c in ['value','minus','plus','ra_deg_J2000','dec_deg_J2000','shift_arcsec','tangential_kms','pa_deg','N_signal','S_signal','N_over_S','radius_pixels','post_smoothing_sigma_px'] else 'TEXT') for c in cols)+')')
  db.executemany('insert into '+table+' values ('+','.join('?' for _ in cols)+')',[[v or None for v in row] for row in r])
db.execute('drop table if exists interpretation')
db.execute('create table interpretation(id text,revision text,status text,mass_solar real,dark_matter_fraction real,redshift real,velocity_kms real,element_abundances text,missing_reason text)')
for id_,st in [('A','unequal colors weaken simple double'),('B','blended'),('C','arc morphology warrants study'),('D','possible interaction or projection')]:
 db.execute('insert into interpretation values (?,?,?,NULL,NULL,NULL,NULL,NULL,?)',(id_,'2026-12-11',st,'No assigned spectra, model or proper motion. Null means unmeasured.'))
db.commit()
print(db.execute('pragma integrity_check').fetchall())
with open('log/retrieval.csv','w') as f:
 w=csv.writer(f);w.writerow(['local_tile','archive_filename','url','bytes','sha256'])
 for key in ['','B','U','L','D']:
  for r in Table.read(key+'products.ecsv'):
   if r['file_suffix'] not in ['_cat','_coadd']:continue
   name=r['filename'];path=key+'_'.join(name.split('_')[-2:]);assert os.stat(path).st_size==r['size']
   with open(path,'rb') as a:w.writerow([key or 'A',name,'https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='+name,r['size'],hashlib.file_digest(a,'sha256').hexdigest()])
