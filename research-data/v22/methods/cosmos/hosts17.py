from scan17 import *
import concurrent.futures as cf
import pandas as pd,numpy as np
from fetch16 import base
sources13.V=V
def get(n):
 a=pd.read_csv('records/planets.csv');s=a[a.hostname=='Kepler-'+str(n)].iloc[0]
 p=SkyCoord(s.ra,s.dec,unit='deg')
 t=MastMissions(mission='roman_wfi').query_region(p,radius=2*u.arcsec,limit=5000)
 t.write(V/(str(n)+'roman.ecsv'),overwrite=True);print(n,len(t),flush=True)
def candidates(n):
 t=read(str(n)+'roman')
 return t[t.fileSetName.str.contains('_p_')].sort_values('visit_start_time')
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(get,[66,67]))
