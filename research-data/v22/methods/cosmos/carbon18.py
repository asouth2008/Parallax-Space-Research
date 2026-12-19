from co18 import *
def ngcfiles():
 top='https://www.canfar.net/storage/vault/file'+path
 g='by_galaxy/ngc1317/ngc1317_12m%2B7m%2Btp_co21'
 d={'sample.fits':top+'phangs_sample_table_v1p6.fits','sample.txt':top+'phangs_sample_table_v1p6_README.txt'}
 for k in ['','_strict_mom1','_strict_mom0','_strict_emom0','_strict_emom1','_broad_mom0','_strict_mask']:
  d['co'+k+'.fits']=top+g+k+'.fits'
 return d
if __name__=='__main__':sources13.fetch(ngcfiles())
