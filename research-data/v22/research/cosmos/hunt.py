from beamplates import *
def survey():
 s=roman('COSMOS','F158','',True);s=s[(s.psf_flags==0)&(s.psf_flux_err>0)&(s.psf_flux>=10*s.psf_flux_err)].copy()
 s=s.reset_index(drop=True);print(len(s),flush=True)
 cut(s,'hunt')
if __name__=='__main__':survey()
