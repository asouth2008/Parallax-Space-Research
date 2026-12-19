from scan18 import *
from fetch16 import base,mast
import pandas as pd,numpy as np
import sources13
sources13.V=V
pts.update(ngc1317=(50.684542,-37.103694),ngc1433=(55.50647,-47.22194),ngc300=(13.72283,-37.68439),tarantula=(84.68,-69.101))
def ps():
 d={}
 for n in [66,67]:
  a=pd.read_csv(V/(str(n)+'ps'),sep=r'\s+')
  for r in a.itertuples():
   d[f'ps{n}{r.filter}.fits']=f'https://ps1images.stsci.edu/cgi-bin/fitscut.cgi?ra={r.ra}&dec={r.dec}&size=241&format=fits&red={r.filename}'
 return d
def start(n):
 if n=='ps':sources13.fetch(ps());return
 scan([n])
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as e:list(e.map(start,['ngc1317','ps','ngc1433','ngc300']))
