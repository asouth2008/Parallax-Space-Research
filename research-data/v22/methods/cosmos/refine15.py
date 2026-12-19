from ulx15 import *
d={'through1.zip':'https://raw.githubusercontent.com/RomanSpaceTelescope/roman-technical-information/main/data/WideFieldInstrument/Imaging/EffectiveAreas/Roman_effarea_tables_20240327.zip'}
for r in ready('n300').itertuples():
 if r.dataRights=='PUBLIC' and r.obs_id=='jw09320-o001_t001_nircam_clear-f277w':d[r.dataURL.split('/')[-1]]=mast+r.dataURL
fetch(d)
