from beammotion import *
from scipy.ndimage import shift
h=pd.read_csv(R/'old_positions.csv');s=pd.read_csv(R/'field_motion.csv',dtype={'source_id':str});top=s[s.test].sort_values('primary_offset',ascending=False)
v=np.load(C/'old.npz');a=np.load(C/'hunt.npz');ix=[top.index.get_loc(i) for i in top.index[top.label.isin([221,111])]]
dr=pd.read_csv(C/'dr4.csv',dtype={'source_id':str})
t=[];imgs=[];models=[];nexts=[];plates=[]
for i in ix:
 u=top.iloc[i];g=h[(h.label==u.label)&(h.peak>10)&(h.n_within60>=10)].sort_values('date')
 l=[]
 for name,q1 in g.groupby(g.date.apply(lambda t:int(t[:4])<2010),sort=False):
  f=q1.sort_values('peak',ascending=False).iloc[0]
  l.append([f.date,f['product'],-f.de,-f.dn,f.ref68,f.ref95,shift(v[f['product']][i],[(f.dn+f.y_mas)/40,(f.de+f.x_mas)/40],order=1,cval=np.nan)])
 for k in ['F150W','F158']:
  f=frames.loc[int(u[k+'_frame'])];x=-u.primary_east if k=='F150W' else 0;y=-u.primary_north if k=='F150W' else 0
  l.append([f.date,f['product'],x,y,None,None,shift(a[k][u.name],[(u[k+'_north']-y)/40,(u[k+'_east']-x)/40],order=1,cval=np.nan)])
 assert len(l)==4
 m=np.array([[Time(r[0]).jyear-2026.932,r[2],r[3]] for r in l])
 mat=np.c_[m[:,0],np.ones(len(l))]
 coeff=np.linalg.lstsq(mat,m[:,1:],rcond=None)[0]
 pred=mat@coeff
 for j,(dt,file,x,y,s68,s95,im) in enumerate(l):
  leave=np.arange(4)!=j
  pos=mat[j]@np.linalg.lstsq(mat[leave],m[leave,1:],rcond=None)[0]
  t.append(dict(label=u.label,night=dt,product=file,epoch=mat[j,0]+2026.932,east=x,north=y,ref68=s68,ref95=s95,fit_e=pred[j,0],fit_n=pred[j,1],omitted_e=pos[0],omitted_n=pos[1],omitted_error=np.linalg.norm(pos-[x,y])))
 def render(im):
  bg=im[(r>31)&(r<47)&np.isfinite(im)];b=im-np.median(bg)
  return np.uint8(255*np.nan_to_num(np.arcsinh(60*np.clip(b/np.nanmax(b[r<23]),0,1))/np.arcsinh(60)))
 arr=np.hstack([render(row[-1]) for row in l]);imgs.append(arr);pack('trackPlate'+str(u.label),jpg(arr))
 pe,pn=coeff[0];sample=top.loc[u.name]
 h0=l[0];res=np.linalg.norm(m[:,1:]-pred,axis=1)
 models.append(dict(label=u.label,ra=u.ra,dec=u.dec,pm_e=pe,pm_n=pn,mu=np.hypot(pe,pn),gal_l=SkyCoord(u.ra,u.dec,unit='deg').galactic.l.deg,gal_b=SkyCoord(u.ra,u.dec,unit='deg').galactic.b.deg,swing=np.hypot(h0[2],h0[3]),ref95=h0[5],mean_miss=np.mean(res),DR3_near=u.anyGaia16,DR4_near=np.hypot(*xy(dr,u.ra,u.dec).T).min(),roman_snr=u.psf_flux/u.psf_flux_err))
 for year in [2028,2030,2035]:
  east,north=coeff[0]*(year-2026.932)
  nexts.append(dict(label=u.label,year=year,shift_e=east,shift_n=north,ra=u.ra+east/3.6e6/np.cos(np.deg2rad(u.dec)),dec=u.dec+north/3.6e6))
 for j0,row in manifest[manifest.field.eq('COSMOS')].iterrows():
  ar=cat(j0);D=np.hypot(*xy(ar,u.ra,u.dec).T);ii=np.nanargmin(D)
  if D[ii]<.2:
   f=ar.iloc[ii]
   plates.append(dict(label=u.label,frame=j0,file=row['name'],band=row.band,utc=row.time,local_label=int(f.label),sep=D[ii],ra=f.ra,dec=f.dec,flux=f.psf_flux,err=f.psf_flux_err,psf_flags=f.psf_flags,image_flags=f.image_flags,warning_flags=f.warning_flags))
cv2.imwrite('/tmp/tracks.jpg',cv2.resize(np.vstack(imgs),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
pack('traces',{k:compact(pd.DataFrame(d),9) for k,d in [('history',t),('model',models),('forecast',nexts),('epochs',plates)]})
for k,d in [('track_history',t),('track_fit',models),('track_forecast',nexts),('track_epoch',plates)]:
 f=pd.DataFrame(d);save(k,f)
print(pd.DataFrame(models).round(4).to_string(index=False));print(pd.DataFrame(t)[['label','night','east','north','omitted_error']].round(2))
print(pd.DataFrame(plates)[['label','frame','band','flux','err','psf_flags']].round(2))
