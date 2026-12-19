import os,sys
from pathlib import Path
base=Path.cwd()
os.chdir('../photometry');sys.path.insert(0,os.getcwd())
from stars import *
import pandas as pd
i=9657
s=pd.read_csv('record/screen.csv',dtype={'GaiaVar_nearest':str})
d=dict(target=9658,ra_deg=v['ra'][i,0],dec_deg=v['dec'][i,0],nn_arcsec=v['nn_distance'][i,0],n=ok[i].sum(),OGLE_nearest=names[jj[i]],OGLE_arcsec=dd[i],GaiaVar_nearest=ga[gj[i]][0],GaiaVar_arcsec=gd[i],VSX_nearest=vs[vj[i]][3].strip(),VSX_arcsec=vd[i])
s=pd.concat([s,pd.DataFrame([d])],ignore_index=True)
s=s[s.target.isin(pd.read_csv(base/'records/extra.csv').target.tolist()+pd.read_csv('record/comparison.csv').target.tolist())]
print(d,len(s));s.to_csv(base/'records/tracked.csv',index=False)
