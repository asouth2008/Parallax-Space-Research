from survey28 import *
def targets():
 for line in Path('raw/ps.txt').read_text().splitlines()[1:]:
  v=line.split();yield 'wide'+v[4]+'.fits','https://ps1images.stsci.edu/cgi-bin/fitscut.cgi?ra=175.984812&dec=2.998551&size=360&format=fits&red='+v[7]
 yield 'wide.fits','https://www.legacysurvey.org/viewer/fits-cutout?ra=175.984812&dec=2.998551&layer=ls-dr10&pixscale=0.262&size=360&bands=grz'
 for tag,query in [('qsoc','SELECT * FROM gaiadr3.qso_candidates WHERE source_id=3799827901155912832'),('crf','SELECT * FROM gaiadr3.gaia_crf3_xm WHERE source_id=3799827901155912832')]:
  yield tag+'.csv','https://gea.esac.esa.int/tap-server/tap/sync?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=query))
 for line in Path('raw/orips.txt').read_text().splitlines()[1:]:
  v=line.split()
  if v[4] in 'riy':yield 'ori'+v[4]+'.fits','https://ps1images.stsci.edu/cgi-bin/fitscut.cgi?ra=83.80565&dec=-5.34855&size=400&format=fits&red='+v[7]
if __name__=='__main__':
 with ThreadPoolExecutor(5) as ex:list(ex.map(lambda args:get(*args),targets()))
