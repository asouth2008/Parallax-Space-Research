from extra20 import *
sha='8ebec41f9a4c82dbccd0eaea700ac4ba91e5baca'
def urls():
 return {k:'https://raw.githubusercontent.com/ryanwhite1/DES-Time-Dilation/'+sha+'/'+k for k in [i+'BAND_pickled_data' for i in 'griz']+['LICENSE','Plot_Generation.py','README.md']}
if __name__=='__main__':sources13.fetch(urls())
header='https://raw.githubusercontent.com/des-science/DES-SN5YR/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/0_DATA/DES-SN5YR_DES/DES-SN5YR_DES_HEAD.FITS.gz'
if __name__=='__main__':sources13.fetch({'head20.fits.gz':header})
