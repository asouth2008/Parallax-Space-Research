from images33 import *
def series():
 a=sorted((r for r in read('roman') if r['fileSetName'].startswith('r0109803001001001')),key=lambda r:r['exposure_start_time'])
 for r in a:
  n=r['fileSetName']+'_cat.parquet';yield get,n,'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'+n
def misc():
 for n in ['ha_flux_sub86a.fits','sii_minus_ha.fits','m33-6cm-filter.fits','m33-20cm-filter.fits','match_ha_flux_sub86a.fits']:
  yield get,n,'https://sundog.stsci.edu/m33/images/'+n
 for r in read('hst'):
  if r['obs_id'].startswith('hst_14610_12_acs_wfc_f'):
   n=r['obs_id']+'_drc.fits';yield get,n,'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/'+n
 for t in sweep():
  if t[0].endswith('tsv'):yield get,t[0]+'2',t[1].replace('vizier.cfa.harvard.edu','vizier.cds.unistra.fr')
 for i in (15,120,212,226):
  r=sorted((r for r in read('roman') if r['fileSetName'].startswith('r0109803001001001')),key=lambda r:r['exposure_start_time'])[i]
  yield plane,dict(r,search_pos=str(r['ra'])+' '+str(r['dec'])),r['fileSetName']
if __name__=='__main__':
 with ThreadPoolExecutor(6)as a, ThreadPoolExecutor(4)as b:
  p=a.map(run,series());q=b.map(run,misc());list(p);list(q)
