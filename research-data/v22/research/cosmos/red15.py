from ulx15 import *
d={}
for r in ready('hubble').itertuples():
 if r.dataRights=='PUBLIC' and r.calib_level==3 and any(k in str(r.dataURL) for k in ['hst_13515_04_acs_wfc_f814w','hst_17520_38_acs_wfc_f814w','hst_17520_39_acs_wfc_f814w']):
  n=r.dataURL.split('/')[-1];d[n]=mast+r.dataURL
if __name__=='__main__':fetch(d)
