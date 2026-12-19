from newbands import *
from astropy.io import fits
d={}
for f in P.glob('*115w.sci'):
 k=fits.open(f)[0].header['ASNTABLE']
 d[k]='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/'+k
run(d,4)
