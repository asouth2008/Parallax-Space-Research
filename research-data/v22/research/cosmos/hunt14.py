from fetch14 import *
import pandas as pd
a=pd.read_csv(P/'m462.csv')
d={'link%d.xml'%i:r.access_url for i,r in a.iterrows() if i!=3}
d['harvard.tsv']='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c=55.531962%20-47.207581&-c.rs=8&-out.max=100&-out=**'
d['gaia.csv']=requests.Request('GET','https://gea.esac.esa.int/tap-server/tap/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT TOP 10 source_id,ra,dec,phot_g_mean_mag,pmra,pmdec,parallax FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',55.531962,-47.207581,0.002))")).prepare().url
src.fetch(d)
