import pandas as pd,numpy as np
t=pd.read_csv('record/comparison.csv')
def get(i):
 z=t[t.target==i].sort_values('hours').copy()
 a=z[['psf_rel','ap02_rel','ap04_rel']].values
 z['rel']=np.median(a/np.median(a[z.hours.between(9,13)],0),1)
 return z
if __name__=='__main__':
 for i in [10756,17046,17938,18534,4280,4396]:
  z=get(i)
  print(i,len(z),z.controls.min(),z.controls.median(),z.utc.min(),z.utc.max())
  print(z.groupby(np.floor(z.hours))['rel'].median().round(2).to_dict())
