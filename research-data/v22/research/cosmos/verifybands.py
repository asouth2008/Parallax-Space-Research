from skynodes import *
def validate():
 rows=[]
 with fits.open(U/'f770w.fits') as ref:
  for b in ['f770w','f1130w','f1280w','f1800w','independent']:
   with fits.open(U/(b+'.fits')) as h:
    for k in 'SCI WHT ERR CON VAR_POISSON VAR_RNOISE VAR_FLAT'.split():
     arr=h[k].data;rows.append(dict(product=b,header=h[0].header['FILTER'],internal_filename=h[0].header['FILENAME'],extension=k,file_sha256=hashlib.file_digest((U/(b+'.fits')).open('rb'),'sha256').hexdigest(),raw_array_sha256=hashlib.sha256(arr.tobytes()).hexdigest(),equal_770=np.array_equal(arr,ref[k].data,equal_nan=True),include_band=h[0].header['FILTER'].lower()==('f1130w' if b=='independent' else b) and (b=='f770w' or not np.array_equal(h[1].data,ref[1].data,equal_nan=True))))
 save('image_checks',pd.DataFrame(rows));print(pd.DataFrame(rows).query("extension=='SCI'"))
def checkarchive():
 from astroquery.mast import Observations
 import astropy.units as u
 t=Observations.query_criteria(obs_collection='JWST',proposal_id='2731',filters='F1130W')
 print(len(t),t['obs_id'][:10])
 t.write('union/miri.ecsv',overwrite=True)
if __name__=='__main__':validate();checkarchive()
