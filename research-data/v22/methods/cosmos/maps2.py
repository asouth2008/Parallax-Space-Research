from maps import *
d={}
for team in ('cats','glafic'):
 for k in ['x-arcsec-deflect.fits','y-arcsec-deflect.fits','z02-magnif.fits','psi.fits','arcs.txt']:
  d[team+'_'+k]=u+team+'/v4/hlsp_frontier_model_abell2744_'+team+'_v4_'+k
d['gladir']=u.replace('missions','pub')+'glafic/v4/'
d['glaread.pdf']=u+'glafic/v4/hlsp_frontier_model_abell2744_glafic_v4_readme.pdf'
parallel(d)
