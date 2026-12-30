from images32 import *
base='https://archive.stsci.edu/missions/hlsp/3d-hst/RELEASE_V4.1.5/UDS/'
def info():
 for k,u in [('gcat.tar.gz',base+'uds_3dhst_v4.1.5_catalogs.tar.gz'),('wfc',base+'UDS_WFC3_V4.1.5/'),('vis8527','https://www.stsci.edu/jwst-program-info/visits/?program=8527'),('uds06',base+'UDS_WFC3_V4.1.5/uds-06/'),('uds17',base+'UDS_WFC3_V4.1.5/uds-17/'),('djatable','https://s3.amazonaws.com/msaexp-nirspec/extractions/nirspec_public_v4.4.json'),('djaPage','https://s3.amazonaws.com/msaexp-nirspec/extractions/nirspec_public_v4.4.html')]:
  yield get,k,u,[],300
 for n in ['06','17']:
  k='uds-'+n
  for suffix in ('F140W','G141'):
   fname=k+'-'+suffix+'_drz_sci.fits'
   yield get,fname,base+'UDS_WFC3_V4.1.5/'+k+'/'+fname
if __name__=='__main__':
 with ThreadPoolExecutor(4)as t:list(t.map(run,info()))
