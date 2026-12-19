from pathlib import Path
import numpy as np,pandas as pd,json
from astropy.coordinates import SkyCoord
from astropy.time import Time
from scipy.spatial import cKDTree
def save(n,a):a.to_csv('records/'+n+'.csv',index=False)
def get(a,n):
 try:return float(a)
 except:return n
def orb():
 for s in Path('pair/orb2').read_text(encoding='latin1').splitlines()[7:]:
  try:
   if s[233] not in '12345':continue
   P=float(s[80:92])*dict(y=1,d=1/365.25,h=1/8766,c=100)[s[92]]
   t=float(s[162:174]);t={'d':lambda:Time(t+2400000,format='jd').byear,'m':lambda:Time(t,format='mjd').byear,'y':lambda:t,'c':lambda:t*100}[s[174]]()
   yield dict(wds=s[19:29],label=s[30:44].strip(),hip=int(get(s[58:64],0)),m1=get(s[66:71],np.nan),m2=get(s[73:78],np.nan),period=P,a=float(s[105:114])*dict(m=.001,a=1,M=60)[s[114]],inc=float(s[125:133]),node=float(s[143:151]),t0=t,e=float(s[187:195]),omega=float(s[205:213]),grade=int(s[233]),ref=s[237:245].strip(),R=(float(s[:2])+float(s[2:4])/60+float(s[4:9])/3600)*15,D=(1 if s[9]=='+' else -1)*(float(s[10:12])+float(s[12:14])/60+float(s[14:18])/3600))
  except (KeyError,ValueError,IndexError):continue
def state(o,t):
 M=(t-o.t0)*2*np.pi/o.period;E=M+o.e*np.sin(M)
 for k in range(15):E-=(E-o.e*np.sin(E)-M)/(1-o.e*np.cos(E))
 x=o.a*(np.cos(E)-o.e);y=o.a*np.sqrt(1-o.e**2)*np.sin(E)
 w,i,N=np.radians([o.omega,o.inc,o.node])
 p=x*np.cos(w)-y*np.sin(w);q=x*np.sin(w)+y*np.cos(w)
 return np.array([p*np.sin(N)+q*np.cos(i)*np.cos(N),p*np.cos(N)-q*np.cos(i)*np.sin(N),q*np.sin(i)])
near=pd.read_csv('records/near_motion.csv',dtype={'source_id':str})
raw=pd.read_csv('raw/cns.tsv',sep='\t',comment='#',dtype=str).iloc[2:]
near['hip']=near.id.map(raw.set_index(raw.CNS5.astype(int)).HIP.apply(lambda x:int(get(x,0))))
near['gj']=near.id.map(raw.set_index(raw.CNS5.astype(int)).GJ.str.strip())
near['ra0']=near.ra+(2000-near.epoch)*near.pmRA/3.6e6/np.cos(np.radians(near.dec))
near['de0']=near.dec+(2000-near.epoch)*near.pmDec/3.6e6
near=near.set_index('id')
def coords(x,y):return SkyCoord(x,y,unit='deg').cartesian.xyz.value.T
b=pd.DataFrame(orb());v=near.dropna(subset=['ra0','de0'])
dst,j=cKDTree(coords(v.ra0,v.de0)).query(coords(b.R,b.D))
b['id']=v.index.values[j];b['sep0']=dst*206264.806
b['HIPmatch']=(b.hip>0)&(b.hip==near.loc[b.id].hip.values)
b=b[(b.sep0<6)&((b.hip==0)|b.HIPmatch|(b.sep0<1))].copy()
b['d']=near.loc[b.id].d.values;b['mass']=(b.d*b.a)**3/b.period**2
if __name__=='__main__':
 print(len(b));print(b.query('a>=4 & m1>=8 or id==5217')[['wds','label','id','m1','m2','period','a','mass','grade','sep0']].round(2).to_string(index=False))
