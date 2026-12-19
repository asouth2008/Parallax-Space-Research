from unionfetch import *
from astropy.table import Table
u=Table.read('union/miri.ecsv')[0]['dataURL'];print(u)
run({'independent.fits':'https://mast.stsci.edu/api/v0.1/Download/file?uri='+u,'independent2.fits':'https://mast.stsci.edu/api/v0.1/Download/file?uri='+u.replace(':','%3A').replace('/','%2F')})
