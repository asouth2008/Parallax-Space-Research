from getplanet17 import *
from urllib.parse import urlencode
import requests,re
def urls():
 a=pd.read_csv('records/planets.csv')
 d={}
 for n in ids:
  s=a[a.hostname=='Kepler-'+str(n)].iloc[0]
  q=f"SELECT * FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{s.ra},{s.dec},0.0028))"
  d[str(n)+'gaia.csv']='https://gea.esac.esa.int/tap-server/tap/sync?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q))
 return d
def extra(n):
 f,u=kep(n,'abc');l=u[:-len(f)]
 t=requests.get(l,timeout=30).text
 a=set(re.findall('kplr[0-9]+-[0-9]+_llc.fits',t));print(n,len(a),flush=True)
 sources13.fetch({k:l+k for k in a})
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as ex:
  ex.submit(sources13.fetch,urls());list(ex.map(extra,ids))
