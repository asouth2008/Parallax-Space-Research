from sources13 import *
base='https://archive.stsci.edu/hlsps/phangs-jwst/v1p1/'
def files():
 return {k+'.fits':base+'ngc0628/hlsp_phangs-jwst_jwst_'+('miri' if k!='f335m' else 'nircam')+'_ngc0628_'+k+'_v1p1_img.fits' for k in ['f770w','f1130w','f2100w','f1000w','f335m']}
if __name__=='__main__':fetch(dict(readme=base+'hlsp_phangs-jwst_jwst_miri-nircam_all_multi_v1p1_readme.txt',**files()))
