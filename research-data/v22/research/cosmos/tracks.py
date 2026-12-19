import pandas as pd,numpy as np, json,re,base64
from pathlib import Path
def raw(k):return Path('planets/'+k)
if raw('keck.txt').exists():
 rows=[];flux=[]
 for planet,r,pa,s in zip('bcd',[1.738,.966,.549],[54.7,300,166],[.023,.024,.030]):
  rows.append(['1998-10-30','Hubble',planet,r*np.sin(np.deg2rad(pa)),r*np.cos(np.deg2rad(pa)),None,None,s,False])
 for line in raw('keck.txt').read_text().splitlines():
  if not re.match(r' 20\d\d \w{3} \d\d[ab]? +-',line) or '±' not in line:continue
  stamp=pd.to_datetime(line[1:12]).date().isoformat()
  a=[float(v) for v in re.findall(r'-?\d\.\d{3}',line[13:])]
  for j in range(len(a)//4):
   x,sx,y,sy=a[4*j:4*j+4]
   rows.append([stamp,'Keck','bcde'[j],-x,y,sx,sy,None,stamp!='2009-08-01' and not(stamp=='2007-08-02' and j==2)])
 for line in raw('hr.txt').read_text().splitlines():
  if not re.match(' HR 8799 [bcde] +(?:F[0-9]|all )',line):continue
  a=line.replace('−','-').split()
  if a[3]=='all':rows.append(['2023-11-05','Webb',a[2],float(a[6]),float(a[9]),float(a[8]),float(a[11]),None,False])
  else:flux.append([a[2],a[3],float(a[4]),float(a[5]),float(a[-3]),float(a[-1])])
 pd.DataFrame(rows,columns='date telescope planet east north sigma_e sigma_n sigma_radial_adopted train'.split()).to_csv('records/hr_positions.csv',index=False)
 pd.DataFrame(flux,columns='planet band wavelength_um snr flux_uJy err_uJy'.split()).to_csv('records/hr_flux.csv',index=False)
d=pd.read_csv('records/hr_positions.csv');f=pd.read_csv('records/hr_flux.csv')
print(d.groupby(['planet','telescope']).size(),len(f))
D=pd.read_csv('records/hosts.csv').set_index('name').loc['HR 8799','pc']
out=[];jack=[]
for planet,a in d.groupby('planet'):
 w=a.iloc[-1];assert w.telescope=='Webb'
 t=(pd.Timestamp(w.date)-pd.to_datetime(a.date)).dt.days.values/-365.25
 z=a.east.values+1j*a.north.values
 train=a.train.values
 line=np.polyfit(t[train],z[train],1)[1]
 angle=np.polyfit(t[train],np.unwrap(np.angle(z[train])),1)[1]
 arc=np.mean(abs(z[train]))*np.exp(1j*angle)
 for idx in np.where(train)[0]:
  m=train.copy();m[idx]=False
  point=np.polyfit(t[m],z[m],1)[1];angle0=np.polyfit(t[m],np.unwrap(np.angle(z[m])),1)[1]
  arctest=np.mean(abs(z[m]))*np.exp(1j*angle0)
  jack.append([planet,a.iloc[idx].date,abs(point-z[-1])*1000,abs(arctest-z[-1])*1000])
 q=f[f.planet==planet].set_index('band');x,y=q.loc['F430M'],q.loc['F410M']
 ratio=x.flux_uJy/y.flux_uJy;err=ratio*np.hypot(x.err_uJy/x.flux_uJy,y.err_uJy/y.flux_uJy)
 out.append([planet,D,sum(train),line.real,line.imag,arc.real,arc.imag,abs(z[-1]-line)*1000,abs(z[-1]-arc)*1000,abs(z[-1])*D,t[0]*-1,abs(z[-1]-z[0])*D,abs(z[-1]-z[0])*D*4.74047/-t[0],ratio,err])
r=pd.DataFrame(out,columns='planet pc n line_e line_n arc_e arc_n line_mas arc_mas projected_AU span_yr chord_AU chord_kms ratio sigma'.split())
jacks=pd.DataFrame(jack,columns='planet removed line_mas arc_mas'.split());jacks.to_csv('records/hr_robust.csv',index=False)
for k in ['min','max']:r[k+'_mas']=r.planet.map(jacks.groupby('planet').arc_mas.agg(k))
print(r.round(4).to_string(index=False))
r.to_csv('records/hr_test.csv',index=False)
j={k:v.to_dict('records') for k,v in [('motion',d.fillna('')),('flux',f),('test',r)]}
for k in ['HR','Hubble']:j[k]='data:image/jpeg;base64,'+base64.b64encode(raw(k+'.jpg').read_bytes()).decode()
Path('assets/imaging').write_text(json.dumps(j,allow_nan=False))
