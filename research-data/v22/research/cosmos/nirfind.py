from astroquery.mast import Observations
a=Observations.query_criteria(obs_collection='JWST',proposal_id='2731',instrument_name='NIRCAM/IMAGE',calib_level=3)
a.write('union/nir.ecsv',overwrite=True)
print(len(a))
print(a[['obs_id','s_ra','s_dec','dataURL']][(a['s_ra']>158)&(a['s_ra']<160)].pformat(max_width=270))
