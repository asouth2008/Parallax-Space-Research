from maps import *
d={'extra_'+k:u+'cats/v4.1/hlsp_frontier_model_abell2744_cats_v4.1_'+k for k in ['readme.txt','x-arcsec-deflect.fits','y-arcsec-deflect.fits','psi.fits','arcs.txt']}
parallel(d)
