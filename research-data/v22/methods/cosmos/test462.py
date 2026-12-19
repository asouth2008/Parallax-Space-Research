from fetch14 import *
import pandas as pd
a=pd.read_csv(P/'gas.csv').set_index('SOURCE_ID').loc['NGC1433_462'];ra,dec=a.RAJ2000,a.DECJ2000
print(ra,dec)
def query(u,t):return requests.Request('GET',u,params={'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':t}).prepare().url
src.fetch({'g462.tsv':requests.Request('GET','https://vizier.cds.unistra.fr/viz-bin/asu-tsv',params={'-source':'I/355/gaiadr3','-c':f'{ra} {dec}','-c.rs':'8','-out':'Source,RA_ICRS,DE_ICRS,Plx,e_Plx,pmRA,pmDE,Gmag,BP-RP,RUWE','-out.add':'_r'}).prepare().url,'s462.csv':query('https://simbad.cds.unistra.fr/simbad/sim-tap/sync',f"SELECT TOP 10 main_id,otype,ra,dec FROM basic WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.003))"),'m462.csv':query('https://archive.eso.org/tap_obs/sync',f"SELECT TOP 100 target_name,dp_id,obs_collection,dataproduct_type,access_url,access_estsize FROM ivoa.ObsCore WHERE instrument_name='MUSE' AND 1=CONTAINS(POINT('ICRS',{ra},{dec}),s_region)")})
