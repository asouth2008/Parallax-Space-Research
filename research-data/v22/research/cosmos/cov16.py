from fetch16 import *
from urllib.parse import urlencode
def get():
 ids='4544 4259 5537 5506 5503 2295 5449 919 4207 4206 5437 5300'.split()
 import pandas as pd
 t=pd.read_csv('records/near_motion.csv',dtype=str)
 wh='source_id IN ('+','.join(t[t.id.isin(ids)].source_id)+')'
 q="SELECT * FROM gaiadr3.gaia_source WHERE "+wh
 d={'gaia.csv':'https://gea.esac.esa.int/tap-server/tap/sync?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q))}
 for i in ['4544','4259','5503','5506','5449','919']:
  a=t[t.id==i].iloc[0]
  d['star'+i+'.tsv']='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=III/284/allstars,III/279/rave_dr5,I/355/gaiadr3&-c='+a.ra+'%20'+a.dec+'&-c.rs=15&-out.all'
 sources13.fetch(d)
if __name__=='__main__':get()
