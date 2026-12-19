from skynodes import *
w=pd.read_csv(R/'emission_clock.csv').set_index('Unique_ID')
v=pd.read_csv(R/'nebular_lines.csv').set_index('Unique_ID')
g=w.join(v[['balmer3','balmer5','oxygen3','oxygen5']])
for k in ['3','5']:
 s=pd.read_parquet(R/('R1000_'+k+'pix.parquet')).set_index('Unique_ID').loc[w.index]
 for line,p in [('HBaA_6563','alpha'),('HBaB_4861','beta'),('HBaG_4340','gamma')]:
  g[p+k]=s[line+'_flux'];g[p+'sn'+k]=s[line+'_flux']/s[line+'_flux_err'].where(s[line+'_flux_err']>0)
 g['gb'+k]=(g['gamma'+k]/g['beta'+k]).where((g['gammasn'+k]>=5)&(g['betasn'+k]>=5))
 g['ratioerr'+k]=g['balmer'+k]*np.hypot(1/g['alphasn'+k],1/g['betasn'+k])
g['edge']=g.ha_um>5.30
g['eligible']=g.balmer3.notna()&g.balmer5.notna()
g['low']=g.eligible&(g.balmer3<2)&(g.balmer5<2)
save('spectral_audit',g.reset_index())
bins=[]
for i,j in [(0,5.3),(4.8,5.1),(5.1,5.3),(5.3,5.48)]:
 b=g[(g.ha_um>i)&(g.ha_um<=j)]
 d=b[b.eligible]
 bins.append(dict(lower=i,upper=j,total=len(b),selected=len(d),low=d.low.sum(),med3=d.balmer3.median(),med5=d.balmer5.median(),n_gamma=d.gb5.count(),med_gamma=d.gb5.median(),ten_both=len(d[d[['alphasn3','alphasn5','betasn3','betasn5']].min(axis=1)>10])))
print(pd.DataFrame(bins).round(3).to_string(index=False))
save('spectral_ranges',pd.DataFrame(bins))
print(g[g.eligible&g.edge][['ha_um','ratioerr3','ratioerr5','gb3','gb5','alphasn3','betasn3']].round(3))
a=g[g.eligible].sort_values('ha_um').reset_index()
pack('redCheck',compact(a[['Unique_ID','z_Spec','ha_um','age_gyr','balmer3','balmer5','ratioerr3','ratioerr5','gb3','gb5','oxygen3','oxygen5','low','edge']],6))
