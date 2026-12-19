from pathlib import Path
import pandas as pd,numpy as np,bs4,json,base64,subprocess
def put(n,a):
 Path('assets/'+n).write_text(json.dumps(a,separators=(',',':'),allow_nan=False))
def records(n,a):
 a.to_csv('records/'+n+'.csv',index=False)
 return json.loads(a.to_json(orient='records',double_precision=6))
data=pd.read_csv('vista/spectralist.csv')
p=pd.read_csv('records/planets.csv')
data['matched']=data.pl_name.isin(p.pl_name)
print('index',len(data),data.pl_name.nunique(),data.matched.sum(),data[data.matched].pl_name.nunique(),data.num_datapoints.sum(),data.spec_type.value_counts())
index={}
for name,t in data.groupby('pl_name'):
 index[name]=[list(row) for row in t[['spec_type','num_datapoints','minwavelng','maxwavelng','bibcode']].itertuples(index=False,name=None)]
put('specindex',json.loads(json.dumps(index).replace('NaN','null')))
a=pd.read_csv('vista/spectra.csv');a=a[a.facility.str.contains("Webb")].copy()
a['ppm']=a.plntransdep*10000;a['err']=(a.plntransdeperr1-a.plntransdeperr2)*5000
assert a.err.min()>0 and (a.plntransdeplim==0).all()
a['set_id']=a.instrument.str.split(' - ').str[-1].str.replace(' pipeline','').str.split('(').str[-1].str.rstrip(')')
bands=[[[3.8,3.95],[4.2,4.5],[4.55,4.7]],[[3.8,3.95],[4.25,4.45],[4.55,4.7]],[[3.90,4.0],[4.0,4.12],[4.12,4.19]]]
out=[];graph={}
for name,t in a.groupby('set_id'):
 t=t.sort_values('centralwavelng');graph[name]=t[['centralwavelng','ppm','err']].round(5).values.tolist()
 for i,windows in enumerate(bands):
  cells=[]
  for lo,hi in windows:
   v=t[(t.centralwavelng>=lo)&(t.centralwavelng<hi)]
   if not len(v):break
   w=v.err**-2
   cells.append([np.average(v.centralwavelng,weights=w),np.average(v.ppm,weights=w),w.sum()**-.5,len(v)])
  if len(cells)!=3:continue
  l,c,r=cells
  f=(c[0]-l[0])/(r[0]-l[0])
  out.append([name,i,c[1]-(1-f)*l[1]-f*r[1],np.linalg.norm([(1-f)*l[2],c[2],f*r[2]]),*np.ravel(cells)])
meas=pd.DataFrame(out,columns=['reduction','band','excess_ppm','se_ppm']+[s+'_'+k for s in ['left','center','right'] for k in ['um','ppm','se','n']])
print(meas.iloc[:,:4].round(1).to_string(index=False))
put('transit39',dict(series=graph,bands=bands,contrasts=records('wasp39_windows',meas)))
records('wasp39_webb',a)
rows=[]
for tr in bs4.BeautifulSoup(open('vista/astro.html'),'lxml').select('table')[0].select('tr')[2:10]:
 cells=[c.get_text(' ',strip=True).split()[0].replace('−','-') for c in tr.select('th,td')]
 rows.append([cells[0],*map(float,cells[1:])])
physical=pd.DataFrame(rows,columns='planet equatorial_radius_km radius_km mass_e24 density rotation_d year_y V albedo gravity_m_s2 escape_kms'.split())
physical['spherical_g']=6.67430e-11*physical.mass_e24*1.e24/(physical.radius_km*1000)**2
physical['flattening_proxy']=1-(physical.radius_km/physical.equatorial_radius_km)**3
print(physical[['planet','gravity_m_s2','spherical_g','flattening_proxy']])
put('phys',records('jpl_physics',physical))
for i,n in enumerate('sun mercury venus_atmosphere earth_daymap mars jupiter saturn uranus neptune moon earth_clouds earth_nightmap venus_surface'.split()):
 f=Path('raw' if i<9 else 'vista')/(n+'.jpg')
 b=subprocess.check_output(['convert',str(f),'-resize','1440x720','-strip','-quality','86','jpeg:-'])
 put('sphere'+str(i),'data:image/jpeg;base64,'+base64.b64encode(b).decode())
put('sphere13','data:image/png;base64,'+base64.b64encode(Path('vista/sspec.png').read_bytes()).decode())
