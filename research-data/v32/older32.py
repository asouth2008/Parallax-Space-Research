from images32 import *
def old():
 for r in read('echo'):
  if r['proposal_id']=='8527' and r['dataRights']=='PUBLIC' and r['obs_id'][8:12] in ['o052','o022','o023'] and r['obs_id'].endswith(('f200w','f444w')):
   yield camera,r['obs_id'],r['s_ra'],r['s_dec'],43
def tables():
 for k,u in [('g141','https://archive.stsci.edu/hlsp/3dhst'),('nirspec','https://s3.amazonaws.com/msaexp-nirspec/extractions/nirspec_public_v4.4.fits'),('program','https://www.stsci.edu/jwst-program-info/program/?program=8527'),('grReadme','https://cdsarc.cds.unistra.fr/ftp/J/ApJS/225/27/ReadMe'),('zw','https://archive.stsci.edu/hlsps/3d-hst/')]:yield get,k,u
 for n,ra,dec in [('maki',347.675,59.921861),('luna',350.8625,56.830833)]:yield get,*jw(n,ra,dec)
if __name__=='__main__':
 with ThreadPoolExecutor(4)as t:list(t.map(run,[*tables(),*old()]))
