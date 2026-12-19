from beammotion import *
b=pd.read_csv(R/'hunt_sources.csv');s=pd.read_csv(R/'beam_centroids.csv',dtype={'source_id':str})
a=s[s.source_id.notna()].copy()
ds,ids=cKDTree(xy(a,150.09344,2.20572)).query(xy(b,150.09344,2.20572))
b['gaia_arcsec']=ds;b['source_id']=np.where(ds<=.22,a.source_id.values[ids],None)
g=pd.read_csv('continuum/gcos.csv',dtype={'source_id':str})
b['anyGaia16']=cKDTree(xy(g,150.09344,2.20572)).query(xy(b,150.09344,2.20572))[0]
b['spec_name']=b.label.map(pd.read_csv('records/cosmos_depth.csv').set_index('w_label').name)
cube=dict(np.load(C/'hunt.npz'))
def shape(v):
 t=prep(v)
 if t is None:return np.nan
 f=np.maximum(t[0],0)
 j,i=np.unravel_index(np.argmax(np.where(r<11,gaussian_filter(f,1),-1)),f.shape)
 D=np.hypot(X+50-i,Y+50-j);return f[D<2.5].sum()/f[D<7].sum()
for k in ['F150W','F158','F277W','F106']:
 b[[k+'_'+v for v in ['east','north','contrast','aperture','noise']]]=[center(z) for z in cube[k]]
 if k.endswith('W'):
  b[k+'_compact']=[shape(z) for z in cube[k]];b[k+'_peaks']=[peaks(z)[0] for z in cube[k]]
for k,m,k2 in [('F150W','F158','primary'),('F277W','F106','alternate')]:
 b[k2+'_ok']=(b[k+'_contrast']>6)&(b[m+'_contrast']>6)&b[k+'_coverage'].gt(.96)&b[m+'_coverage'].gt(.96)&b[k+'_peaks'].eq(1)
 for v in ['east','north']:
  p=b[m+'_'+v]-b[k+'_'+v];key=b[k+'_frame']
  t=b[k2+'_ok']&b.source_id.isna()&b.anyGaia16.gt(.6)&p.abs().lt(180)
  ref=p[t].groupby(key[t]).agg(['size','median']);ref=ref[ref['size']>=8]
  b[k2+'_'+v]=p-key.map(ref['median'])
 b[k2+'_offset']=np.hypot(b[k2+'_east'],b[k2+'_north'])
b['consistency']=np.hypot(b.primary_east-b.alternate_east,b.primary_north-b.alternate_north)
b['test']=b.primary_ok&b.alternate_ok&b.primary_offset.gt(45)&b.consistency.lt(25)
print('all',len(b),sum(b.primary_ok&b.alternate_ok),b.test.sum(),'gaia',b[b.test].source_id.notna().sum())
print(b[b.test].sort_values('primary_offset',ascending=False)[['label','source_id','spec_name','anyGaia16','F150W_compact','F277W_compact','primary_offset','consistency']].round(3).head(26).to_string())
save('field_motion',b)
top=b[b.test].sort_values('primary_offset',ascending=False)
arr=[]
for i in top.index:
 arr.append(np.hstack([mono(cube[k][i]) for k in ['F150W','F277W','F106','F158']]))
if arr:
 cv2.imwrite('/tmp/hunt.jpg',np.vstack(arr[:12]))
 pack('huntStamps',jpg(np.vstack(arr)));pack('huntInfo',compact(top,8))
