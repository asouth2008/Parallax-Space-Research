from survey28 import *
def more():
 for i in 'gri':
  yield 'ps'+i+'.fits','https://ps1images.stsci.edu/cgi-bin/fitscut.cgi?ra=175.984812&dec=2.998551&size=192&format=fits&red=/rings.v3.skycell/1366/075/rings.v3.skycell.1366.075.stk.'+i+'.unconv.fits'
 for nm,q in [('agn','SELECT source_id,in_qsoc_candidates,in_gaia_crf3,redshift_qsoc FROM gaiadr3.qso_candidates WHERE source_id=3799827901155912832'),('nearby','SELECT source_id,phot_g_mean_mag,pmra_error,pmdec_error,parallax,parallax_error FROM gaiadr3.gaia_source WHERE source_id=3799827901155912832')]:
  yield nm+'.csv','https://gea.esac.esa.int/tap-server/tap/sync?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q))
 yield 'denver.txt',horizons('coord@399','-104.9903,39.7392,1.61')
 yield 'cyg.fits','https://www.legacysurvey.org/viewer/fits-cutout?ra=314.55&dec=43.79&layer=ls-dr10&pixscale=0.56&size=300&bands=grz'
 yield 'gq.csv',gaia(175.984812,2.998551,.04)
 yield 'm31.fits','https://www.legacysurvey.org/viewer/fits-cutout?ra=10.68458&dec=41.26917&layer=ls-dr10&pixscale=2&size=500&bands=grz'
 yield 'orips.txt','https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra=83.80565&dec=-5.34855&filters=griy'
if __name__=='__main__':
 with ThreadPoolExecutor(4) as ex:list(ex.map(lambda args:get(*args),more()))
