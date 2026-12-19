from get import *
u='https://archive.stsci.edu/missions/hlsp/frontier/abell2744/models/'
def files(model):
 b=u+model+'/v4/hlsp_frontier_model_abell2744_'+model+'_v4_'
 return {model+'_'+k:b+k for k in ('readme.txt','x-deflect.fits','y-deflect.fits','kappa.fits','gamma.fits')}
if __name__=='__main__':
 parallel({**files('cats'),**files('glafic'),'dir':u.replace('missions','pub')+'cats/v4/'})
