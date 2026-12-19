from connect14 import *
def velocity():
 a=pd.read_csv(P/'gas.csv').sort_values('SOURCE_ID')
 d=table('gas_catalog');assert (a.SOURCE_ID.values==d.SOURCE_ID.values).all()
 c='NII6583_VEL OIII5006_VEL NII6583_VEL_ERR OIII5006_VEL_ERR HA6562_SIGMA HA6562_SIGMA_ERR OIII5006_SIGMA NII6583_SIGMA'.split()
 d[c]=a[c].values
 d['local_v']=np.nan;d['radius12']=np.nan
 for g,b in d[d.clean].groupby('GAL_NAME'):
  p=SkyCoord(b.RAJ2000,b.DECJ2000,unit='deg')
  dist,j=cKDTree(p.cartesian.xyz.value.T).query(p.cartesian.xyz.value.T,k=13)
  d.loc[b.index,'local_v']=np.median(b.HA6562_VEL.values[j[:,1:]],axis=1)
  d.loc[b.index,'radius12']=np.degrees(2*np.arcsin(dist[:,-1]/2))*3600
 d['deltaN']=d.HA6562_VEL-d.NII6583_VEL
 d['deltaLocal']=d.HA6562_VEL-d.local_v
 q=d[d.clean & (d.HA6562_FLUX>5*d.HA6562_FLUX_ERR)&(d.NII6583_FLUX>5*d.NII6583_FLUX_ERR)]
 print(len(q),q.deltaN.abs().describe(),q.loc[q.deltaN.abs().nlargest(5).index]['SOURCE_ID deltaN deltaLocal local_v radius12 HA6562_VEL NII6583_VEL OIII5006_VEL'.split()].round(3).to_string(index=False))
 d.to_csv(R/'gas_catalog.csv',index=False,float_format='%.10g')
if __name__=='__main__':
 velocity();visual()
