from skynodes import *
q=pd.read_csv(R/'cliff_sources.csv',dtype={'source_id':str})
X=xy(q,159.213,-58.624);runs=[]
for k in ['f770w','f1130w','f1280w','f1800w','jet_arcsec']:
 f=q[q.secure&q[k].gt(0)&q.f200.between(5,35)].copy()
 for scale in [30,60,90]:
  for a in [0,.25,.50,.75]:
   for b in [0,.25,.50,.75]:
    for m in [0,.5]:
     f['cell']=np.floor(X[f.index,0]/scale+a)*100+np.floor(X[f.index,1]/scale+b)
     f['mag']=np.floor(f.f200+m)
     c=f[f.cls==1].groupby(['cell','mag'])[k].agg(['median','size'])
     t=f[f.cls==0].join(c,on=['cell','mag']);t=t[t['size']>=5]
     runs.append(dict(observable=k,grid_arcsec=scale,shift_x=a,shift_y=b,shift_mag=m,n=len(t),median_ratio=(t[k]/t['median']).median(),share_above=np.mean(t[k]>t['median'])))
s=pd.DataFrame(runs);save('field_sensitivity',s)
print(s.groupby(['observable','grid_arcsec']).median_ratio.agg(['min','median','max']))
# Same sequence of quality cuts on shifted positions. Do not count same-day repeats as independent confirmations.
a,d=150.09344,2.20572
s=fits.getdata('union/spec.fits',1);s=s[(abs(s['ra_corrected']-a)<.045)&(abs(s['dec_corrected']-d)<.045)]
t=pd.DataFrame({k:s[k].tolist() for k in 'Id_specz ra_corrected dec_corrected specz Confidence_level Id_COSMOS25 ra_COSMOS25 dec_COSMOS25'.split()}).rename(columns={'ra_corrected':'ra','dec_corrected':'dec','specz':'z'})
q=roman('COSMOS','F158','',True)
X=xy(q,a,d);Y=xy(t,a,d)
Z=xy(t[['ra_COSMOS25','dec_COSMOS25']].rename(columns={'ra_COSMOS25':'ra','dec_COSMOS25':'dec'}),a,d)
out=[]
for length in [0,2,5,9]:
 for deg in (range(0,360,45) if length else [0]):
  moved=X+length*np.array([np.cos(np.radians(deg)),np.sin(np.radians(deg))])
  j,dist,valid=cross(moved,Y,.28)
  step=(t.Confidence_level.ge(95)&t.Id_COSMOS25.gt(0)&t.z.gt(.001)&t.z.lt(20)).values[j]&valid&(np.linalg.norm(Z[j]-moved,axis=1)<.30)
  out.append([length,deg,valid.sum(),step.sum(),sum(step&(t.z.values[j]>4))])
s=pd.DataFrame(out,columns='shift angle links retained above_z4'.split());print(s.iloc[0]);print(s.iloc[1:].agg(['min','mean','max']));save('cosmos_controls',s)
