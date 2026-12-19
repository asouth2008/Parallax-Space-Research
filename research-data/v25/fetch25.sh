#!/bin/bash
# Run in a new working directory. These public searches produce mutable results.
set -eu
D="$(cd "$(dirname "$0")" && pwd)"
mkdir raw work out
curl -fsSL --max-time 125 https://mast.stsci.edu/search/roman/api/v0.1/search -H 'Content-Type: application/json' -d '{"limit":20000,"select_cols":["fileSetName","filedate","program","program_title","exposure_start_time","optical_element","detector","ra","dec","calibration_software_version","effective_exposure_time","crds_context","exposure_end_time","productLevel","exposure_type","data_release_id"],"skip_count":true,"target":["136.353804 -70.065093","55.566163 -47.218395","264.343789 73.128312"],"radius":0.1,"radius_units":"arcseconds"}' -o sites.json && wc -c sites.json
curl --max-time 180 -fsSL https://mast.stsci.edu/api/v0/invoke --data-urlencode 'request={"service":"Mast.Caom.Filtered","format":"json","params":{"columns":"obs_id,proposal_id,target_name,filters,t_min,t_max,t_obs_release,s_ra,s_dec,t_exptime","filters":[{"paramName":"obs_collection","values":["JWST"]},{"paramName":"calib_level","values":[3]},{"paramName":"dataproduct_type","values":["image"]},{"paramName":"t_obs_release","values":[{"min":61379,"max":61394}]}]},"pagesize":15000,"page":1}' -o webb25.json
curl --max-time 180 -fsSL https://mast.stsci.edu/api/v0/invoke --data-urlencode 'request={"service":"Mast.Caom.Filtered","format":"json","params":{"columns":"obs_id,proposal_id,target_name,filters,t_min,t_max,t_obs_release,s_ra,s_dec,t_exptime","filters":[{"paramName":"obs_collection","values":["JWST"]},{"paramName":"calib_level","values":[3]},{"paramName":"dataproduct_type","values":["spectrum"]},{"paramName":"t_obs_release","values":[{"min":61379,"max":61394}]}]},"pagesize":15000,"page":1}' -o spec25.json
curl -fsSL --max-time 125 https://mast.stsci.edu/search/roman/api/v0.1/search -H 'Content-Type: application/json' -d '{"conditions":[{"exposure_start_time":">=2026-12-12"},{"exposure_start_time":"<2026-12-20"},{"exposure_type":"WFI_IMAGE"},{"detector":"WFI18"}],"limit":20000,"select_cols":["fileSetName","filedate","program","program_title","exposure_start_time","optical_element","detector","ra","dec","calibration_software_version","effective_exposure_time","crds_context","exposure_end_time"],"skip_count":true}' -o recent.json && wc -c recent.json
python "$D/public25.py"
python "$D/spectra25.py"
python "$D/cut25.py"
python "$D/strips25.py"
