import numpy as np,pandas as pd, json,base64,glob,re,os
from astropy.coordinates import SkyCoord
from astropy.cosmology import Planck18
import astropy.units as u
from pathlib import Path
def read(k):
 d=pd.read_csv('raw/'+k+'.tsv',comment='#',sep='\t',dtype=str).iloc[2:].reset_index(drop=True)
 return d.apply(lambda a:a.str.strip())
N=lambda a:pd.to_numeric(a,errors='coerce')
if __name__=='__main__':
 a=read('cns');print(a.assign(x=N(a.plx)).nlargest(17,'x')[['CNS5','GJ','HIP','plx','RV','SimbadName']])
 for f in ('mr','oc','lg','qz','high'):
  d=read(f);print(f,len(d),d.iloc[-1,:4].values)
