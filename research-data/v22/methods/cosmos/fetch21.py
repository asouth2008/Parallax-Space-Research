from pathlib import Path
import sources13,requests
V=Path('vault21');sources13.V=V
def comet(c,name):
 p=dict(format='text',COMMAND="'"+name+"'",OBJ_DATA="'YES'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'VECTORS'",CENTER="'500@10'",START_TIME="'"+c+"-01-01'",STOP_TIME="'"+str(int(c)+2)+"-01-01'",STEP_SIZE="'2 d'",CSV_FORMAT="'YES'",VEC_TABLE="'2'",VEC_CORR="'NONE'",OUT_UNITS="'KM-S'")
 return requests.Request('GET','https://ssd.jpl.nasa.gov/api/horizons.api',params=p).prepare().url
def urls():
 u={'pulsars.tar.gz':'https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/psrcat_pkg.tar.gz'}
 for i,c in enumerate(['2017','2019','2025']):
  for name in [str(i+1)+'I','399','599','499','299','199']:u[c+name+'.txt']=comet(c,name)
 for k in ['mean','cov']:
  u[k+'.txt']='https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_'+k+'.txt'
 u['bao.json']='https://api.github.com/repos/CobayaSampler/bao_data/contents/desi_bao_dr2'
 return u
if __name__=='__main__':sources13.fetch(urls())
