from ulx15 import *
def fields():
 d={}
 for r in ready('roman').itertuples():
  if '_p_' in r.fileSetName:
   n=r.fileSetName+'_cat.parquet';d[n]=base+n
 for r in ready('hubble').itertuples():
  if r.dataRights=='PUBLIC' and r.calib_level==3 and any(k in str(r.dataURL) for k in ['hst_13515_04_acs_wfc_f606w','hst_17520_38_acs_wfc_f606w','hst_17520_39_acs_wfc_f606w']):
   n=r.dataURL.split('/')[-1];d[n]=mast+r.dataURL
 return d
if __name__=='__main__':
 d=ready('n300')
 for r in d.query('calib_level==3 and instrument_name=="NIRCAM/IMAGE" and dataRights=="PUBLIC" and filters=="F150W"').itertuples():
  print(r.obs_id,r.t_min,r.s_region[:147],flush=True)
 fetch(fields())
