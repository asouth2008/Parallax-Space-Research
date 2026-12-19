from skynodes import *
from horizon18 import links,V
def check(b):
 out=[]
 for k,u in links().items():
  t=(V/k).read_text();r=t.split('$$SOE')[1].strip().splitlines()[0].split(',')
  assert '2026-Dec-12 00:00' in r[0]
  ra,dec,d,lt=[float(r[i]) for i in [3,4,5,7]]
  p=b[b.spkid==20000000+int(k[3:-4])].iloc[0]
  s=SkyCoord(ra,dec,unit='deg').separation(SkyCoord(p.ra,p.dec,unit='deg')).arcsec
  out.append(dict(spkid=p.spkid,name=p['name'],ra=ra,dec=dec,au=d,lag_s=lt*60,offset_as=s,lag_error_s=p.lag_s-lt*60,url=u,digest=hashlib.sha256((V/k).read_bytes()).hexdigest()))
 return pd.DataFrame(out)
if __name__=='__main__':print(check(pd.read_csv(R/'rock_light.csv')).iloc[:,:8].round(4).to_string(index=False))
