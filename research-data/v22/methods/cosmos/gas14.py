from fetch14 import *
if __name__=='__main__':
 d={n+'.csv':tap('SELECT * FROM safcat.PHANGS_DR1_NebCat WHERE GAL_NAME IN ('+q+')') for n,q in [('gas',"'NGC0628','NGC1433'"),('gas2',"'ngc0628','ngc1433'")]}
 d['muse.pdf']='https://www.eso.org/rm/api/v1/public/releaseDescriptions/235'
 d['1433.fits']='https://archive.stsci.edu/hlsps/phangs-jwst/v1p1/ngc1433/hlsp_phangs-jwst_jwst_miri_ngc1433_f770w_v1p1_img.fits'
 src.fetch(d)
