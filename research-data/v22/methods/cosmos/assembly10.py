from skynodes import *
s=pd.read_csv(R/'detector_flux.csv');native=pd.read_csv(R/'native_pixels.csv');other=pd.read_csv(R/'native_motion.csv')
dith=np.load(R/'dithers.npz');check=[];plates=[]
for i,j in [(221,2),(111,3)]:
 v=s[s.label==i];u=native[native.label==i].set_index('frame')
 for k in [16,28,40,60]:
  key='nJy'+str(k)
  raw=u.loc[1,key]/u.loc[j,key]
  f=v[v.core_bad==0]
  med=f.groupby('day')[key].median().values
  mean=f.groupby('day')[key].mean().values
  allmed=v.groupby('day')[key].median().values
  check.append(dict(label=i,ap=k,mosaic=raw,median=med[0]/med[1],mean=mean[0]/mean[1],allmed=allmed[0]/allmed[1],m23=u.loc[1,key],m25=u.loc[j,key],d23=med[0],d25=med[1]))
for a in s.itertuples():
 v=dith[a.product][25:72,25:72]-a.sky
 plates.append(np.uint8(255*np.arcsinh(80*np.clip(np.nan_to_num(v)/80,0,1))/np.arcsinh(80)))
c=pd.DataFrame(check);print(c.round(4).to_string(index=False));save('exposure_test',c)
pack('pixelCheck',dict(rows=compact(s.drop(columns=['sha256','url'])),plates=jpg(np.hstack(plates)),compare=compact(c),motions=compact(other)))
