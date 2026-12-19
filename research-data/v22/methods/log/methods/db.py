import glob,numpy as np,sqlite3,csv,hashlib,os,pyarrow.parquet as pq
from astropy.coordinates import SkyCoord
from astropy.table import Table
import astropy.units as u
db=sqlite3.connect('log/atlas.sqlite')
db.executescript('''PRAGMA journal_mode=OFF;
DROP TABLE IF EXISTS observation;
DROP TABLE IF EXISTS detection;
DROP TABLE IF EXISTS feature;
DROP TABLE IF EXISTS pair;
CREATE TABLE observation(tile TEXT,band TEXT,filename TEXT PRIMARY KEY,first_utc TEXT,last_utc TEXT,mean_utc TEXT,exposure_s REAL,scale_arcsec REAL,rows INT,sha256 TEXT);
CREATE TABLE detection(file TEXT,label INTEGER,ra_deg REAL,dec_deg REAL,x_pix REAL,y_pix REAL,mag_ab REAL,mag_error REAL,kron_njy REAL,kron_err_njy REAL,fwhm_arcsec REAL,ellipticity REAL,orientation_sky_deg REAL,extended INT,warning_flags INT,image_flags INT,PRIMARY KEY(file,label)) WITHOUT ROWID;
CREATE TABLE feature(id TEXT PRIMARY KEY,tile TEXT,label213 INTEGER,ra_deg REAL,dec_deg REAL,galactic_l REAL,galactic_b REAL,mag213 REAL,err_mag213 REAL,notes TEXT);
CREATE TABLE pair(center TEXT,feature TEXT,separation_arcsec REAL,position_angle_deg REAL);
''')
cols='label ra dec x_centroid y_centroid kron_abmag kron_abmag_err kron_flux kron_flux_err fwhm ellipticity orientation_sky is_extended warning_flags image_flags'.split()
samples=[('A',37,'A','central galaxy'),('A',409,'A-N','northern red feature'),('A',287,'A-S','southern feature'),('A',1225,'A-NE','outer blue structure, catalog centroid'),('B',292,'B','central blend'),('B',555,'B-NW','nearby emission, association uncertain'),('U',37,'C','DESJ032348-370755'),('U',186,'C-NE','bright part of curved feature'),('U',782,'C-S','southern neighbor'),('D',57,'D','DESJ032316-371656'),('D',694,'D-SW','neighbor')]
pos={}
for f in sorted(glob.glob('*_cat.parquet')):
 p=pq.read_table(f,columns=cols)
 meta=p.schema.metadata
 def m(k):return meta[('roman.meta.'+k).encode()].decode()
 k=f.split('f')[0] or 'A';b=f.split('_')[0][-4:]
 name=m('filename');sha=hashlib.sha256(open(f,'rb').read()).hexdigest()
 db.execute('INSERT INTO observation VALUES (?,?,?,?,?,?,?,?,?,?)',(k,b,name,*[m('coadd_info.'+s) for s in ['time_first','time_last','time_mean','exposure_time']],3600*float(m('wcsinfo.pixel_scale')),len(p),sha))
 d=p.to_pydict()
 db.executemany('INSERT INTO detection VALUES ('+','.join(['?']*16)+')',((name,*r) for r in zip(*d.values())))
 for tile,label,code,desc in samples:
  if tile!=k or b!='f213':continue
  i=d['label'].index(label);ra,de=d['ra'][i],d['dec'][i]
  s=SkyCoord(ra,de,unit='deg');pos[code]=s
  db.execute('INSERT INTO feature VALUES (?,?,?,?,?,?,?,?,?,?)',(code,k,label,ra,de,float(s.galactic.l.deg),float(s.galactic.b.deg),d['kron_abmag'][i],d['kron_abmag_err'][i],desc))
for k,s in pos.items():
 if '-' in k:
  q=pos[k[0]];db.execute('INSERT INTO pair VALUES (?,?,?,?)',(k[0],k,float(q.separation(s).arcsec),float(q.position_angle(s).deg)))
db.execute('CREATE INDEX sky ON detection(dec_deg,ra_deg)')
for t in ['feature','observation','pair']:
 with open('log/'+t+'.csv','w') as f:
  w=csv.writer(f);q=db.execute('select * from '+t);w.writerow([r[0] for r in q.description]);w.writerows(q)
print(db.execute('select tile,sum(rows) from observation group by tile').fetchall());print(db.execute('select * from pair').fetchall())
db.commit()
