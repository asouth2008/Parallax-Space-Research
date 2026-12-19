from long import *
import pandas as pd
rows=[]
for i in np.load('cut/g00.npz')['ids']:
 for j in range(15):
  t=ts[j];k=idx[i,j]
  rows.append([i,j,time[j],files[j][5:],ds[i,j],int(ok[i,j]),*[t[c][k] for c in 'label ra dec fwhm nn_distance psf_flux aper02_flux aper04_flux aper08_flux aper16_flux'.split()]])
df=pd.DataFrame(rows,columns='id0 epoch utc filename distance_arcsec clean label ra dec fwhm nn_distance psf_flux aper02_flux aper04_flux aper08_flux aper16_flux'.split())
df.to_csv('record/GC.csv',index=False)
print(df[df.id0==11089][['utc','fwhm','nn_distance','psf_flux','aper04_flux','aper16_flux']])
