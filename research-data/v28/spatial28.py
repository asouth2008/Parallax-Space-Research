from survey28 import *
def spatial(m,t,x,y):
 q=dict(service='Mast.Caom.Filtered.Position',format='json',params=dict(position=f'{x}, {y}, 0.0002',columns='obs_id,obsid,proposal_id,instrument_name,filters,t_min,t_max,t_obs_release,dataRights,calib_level,s_ra,s_dec,target_name,dataproduct_type',filters=[dict(paramName='obs_collection',values=[m]),dict(paramName='dataproduct_type',values=['image'])]),page=1,pagesize=10000)
 return t+'-'+m+'.json',mast,['--data-urlencode','request='+json.dumps(q)]
def roman():
 q=dict(target=['83.80565 -5.34855','159.213 -58.624','51.9 -52.55'],radius=.1,radius_units='arcseconds',conditions=[],limit=10000,select_cols=['fileSetName','filedate','exposure_start_time','exposure_end_time','program','detector','ra','dec','optical_element','calibration_software_version','crds_context'],skip_count=True)
 return 'roman.json','https://mast.stsci.edu/search/roman/api/v0.1/search',['-H','Content-Type: application/json','-d',json.dumps(q)]
if __name__=='__main__':
 jobs=[spatial(m,k,x,y) for m in ('JWST','HST') for k,x,y in [('ori',83.80565,-5.34855),('car',159.213,-58.624)]]
 jobs+=[roman(),('abell.fits','https://www.legacysurvey.org/viewer/fits-cutout?ra=51.9&dec=-52.55&layer=ls-dr10&pixscale=0.45&size=480&bands=grz')]
 with ThreadPoolExecutor(6) as ex:list(ex.map(lambda args:get(*args),jobs))
