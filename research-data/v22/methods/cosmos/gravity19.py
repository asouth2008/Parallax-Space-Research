from skynodes import *
from astropy.io.votable import parse_single_table
def orbits():
 # GRAVITY Collaboration, arXiv 2112.07478 Table B.1, 4-star fit
 center=[['S2',.12495,.88441,134.70,228.19,66.25,2018.3789],['S29',.3975,.9693,144.37,7.,205.79,2021.4104],['S38',.14254,.8145,166.65,109.45,27.17,2022.7044],['S55',.10440,.7267,158.52,314.94,322.78,2021.6940]]
 g=[[n,'Sgr A*',4297000,a*8277,e,i,O,w,t,'nucleus'] for n,a,e,i,O,w,t in center]
 for n,(a,e,i,L,varpi,O) in zip('Mercury Venus Earth Mars Jupiter Saturn Uranus Neptune'.split(),json.load(open('assets/elements'))[::2]):
  g.append([n,'Sun',1,a,e,i,O,varpi-O,2000-((L-varpi+180)%360-180)/360*a**1.5,'solar'])
 d=pd.read_csv(R/'planets.csv');d=d[(d.pl_orbeccen>0)&(d.pl_orbeccen<1)&(d.pl_orbeccenlim==0)&(d.st_mass>0)&(d.pl_orbsmax>0)&(d.pl_orbsmaxlim==0)&(d.pl_orbsmax_calc==0)&(d.pl_controv_flag==0)]
 for r in d.itertuples():g.append([r.pl_name,r.hostname,r.st_mass,r.pl_orbsmax,r.pl_orbeccen,None,None,None,None,'exoplanet'])
 d=pd.DataFrame(g,columns='name host mass a e inc node omega peri family'.split())
 d['period']=np.sqrt(d.a**3/d.mass)
 d['closest']=d.a*(1-d.e);d['far']=d.a*(1+d.e)
 gm=1.32712440018e11*d.mass;au=149597870.7;c=299792.458
 d['vmax']=np.sqrt(gm*(1+d.e)/(d.closest*au))
 d['light_s']=d.closest*au/c
 d['advance_as']=np.rad2deg(6*np.pi*gm/(c*c*au*d.a*(1-d.e**2)))*3600
 d['century_as']=100*d.advance_as/d.period
 d['redshift_kms']=(gm/(au*d.closest)+.5*d.vmax**2)/c
 save('apsides',d);print(len(d),d.head(5).round(3).to_string(index=False))
 pack('apsides19',compact(d,9))
def spectra():
 d=pd.read_csv(R/'JADES.csv');d=d[d.z_Spec_flag.isin(['A','B'])&(d.z_Spec>0)]
 out=[];bands={};rows=[]
 for p in sorted(Path('vault19').glob('F*.xml')):
  data=parse_single_table(p).array;lam=np.array(data['Wavelength'],float)/1e4;t=np.array(data['Transmission'],float);t/=max(t)
  bands[p.stem]=np.c_[lam,t].round(6).tolist()
  for line,name,rest in [('HBaA_6563','Hα',.656461),('O3_5007','[O III]',.500824),('HBaB_4861','Hβ',.486268),('O2_3727','[O II]',.37285)]:
   q=d.copy();q['sn']=q[[line+'_3',line+'_5']].min(axis=1,skipna=False)
   q['wave']=rest*(1+q.z_Spec);q['through']=np.interp(q.wave,lam,t,left=0,right=0)
   q=q[(q.through>=.5)&(q.sn>=5)]
   rows.append([p.stem,name,rest,lam[t>=.5].min()/rest-1,lam[t>=.5].max()/rest-1,len(q)])
   for r in q.itertuples():out.append([p.stem,name,r.Unique_ID,r.z_Spec,r.z_Spec_flag,r.wave,r.sn,r.through,r.lookback_Gyr,r.comoving_Mpc])
 s=pd.DataFrame(out,columns='band species target z flag wave sn throughput time mpc'.split())
 b=pd.DataFrame(rows,columns='band species rest zmin zmax hits'.split())
 print(b.to_string(index=False),s.target.nunique(),len(s),len(set(s.target)-set(pd.read_csv(R/'deep.csv').name)))
 save('band_lines',s);save('band_windows',b)
 pack('bands19',dict(curves=bands,lines=compact(s.sort_values('sn',ascending=False),7),windows=compact(b,7)))
def fields():
 rows=[]
 for name,x,y,dist,id in [('Sgr A* field',266.416837,-29.00781,8277,5),('Sagittarius B2',266.84,-28.38,8000,6)]:
  c=SkyCoord(x,y,unit='deg').galactic;rows.append([name,2,x,y,'field',id,c.l.deg,c.b.deg,np.log10(dist*1.02927125e8),np.log10(dist)])
 save('center_fields',pd.DataFrame(rows,columns=json.load(open('assets/depth18'))['rows']['columns']))
 print(rows)
if __name__=='__main__':orbits();spectra();fields()
