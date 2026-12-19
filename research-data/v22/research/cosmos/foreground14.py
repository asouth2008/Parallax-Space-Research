from connect14 import *
def compute():
 d=table('gas_catalog');rows=[];trials=[]
 for g,h in d[d.clean].groupby('GAL_NAME'):
  t=pd.read_csv(P/(g+'.csv'),dtype={'source_id':str})
  t=t[((abs(t.pmra)>5*t.pmra_error)|(abs(t.pmdec)>5*t.pmdec_error))&(t.ruwe<1.4)].reset_index(drop=True)
  v=SkyCoord(t.ra,t.dec,unit='deg');pos=SkyCoord(h.RAJ2000,h.DECJ2000,unit='deg')
  j,sep,_=pos.match_to_catalog_sky(v)
  for i in np.where(sep.arcsec<=1)[0]:
   a=h.iloc[i];o=t.iloc[j[i]];rows.append(dict(nebula=a.SOURCE_ID,arcsec=sep.arcsec[i],deltaN=a.deltaN,**o.to_dict()))
  for radius in [0,4,7,10]:
   for phi in (range(0,360,15) if radius else [0]):
    _,r,_=pos.directional_offset_by(phi*np.pi/180,radius*np.pi/648000).match_to_catalog_sky(v)
    trials.append(dict(galaxy=g,radius=radius,angle=phi,n1=sum(r.arcsec<=1),n02=sum(r.arcsec<=.2),moving=len(t)))
 r=pd.DataFrame(rows);s=pd.DataFrame(trials)
 print(r[['nebula','arcsec','deltaN','phot_g_mean_mag']].round(3).to_string(index=False));print(s.groupby(['galaxy','radius']).agg({'n1':['min','median','max'],'n02':['min','max'],'moving':'max'}))
 print('peak overlaps',table('nebula_peaks').source_id.isin(r.nebula).sum())
 return dict(gas_gaia=r,gas_gaia_shifts=s)
if __name__=='__main__':
 for k,a in compute().items():save(k,a)
