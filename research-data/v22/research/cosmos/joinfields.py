from skynodes import *
stats=[];root={}
def match(k,q,t,a,d,r):
 x=xy(q,a,d);y=xy(t,a,d);j,b,v=cross(x,y,r);ctrl=controls(x,y,r)
 print(k,len(x),len(y),sum(v),np.median(b[v]),ctrl.min(),ctrl.mean(),ctrl.max(),flush=True)
 for i,f in enumerate(ctrl):stats.append(dict(test=k,tolerance=r,queries=len(q),comparison=len(t),accepted=sum(v),median_arcsec=np.median(b[v]),offset_arcsec=[2,5,9][i//8],angle_deg=i%8*45,shift_matches=f))
 m=t.iloc[j].reset_index(drop=True).copy();m['sep']=b
 m=m.where(pd.DataFrame(np.broadcast_to(v[:,None],m.shape),columns=m.columns))
 return m
def webb():
 a=pd.read_fwf('union/3.mrt',skiprows=66,header=None,colspecs=[(0,5),(6,14),(15,23),(24,33),(34,42),(43,48),(49,54),(55,60),(61,66),(67,72),(73,78),(422,423),(424,428),(465,470)],names='seq ra dec x y f090 f187 f200 f335 f444 f470 cls prob secure'.split())
 print(a.groupby(['cls','secure']).size(),a.ra.describe())
 return a
def cliffs():
 q=webb();a,d=159.213,-58.624
 y,z=[roman('Carina','F213',v) for v in ['55y30','56y30']]
 t=pd.concat([y[y.ra>=159.2255],z[z.ra<159.2255]],ignore_index=True)
 m=match('Carina',q,t,a,d,.26)
 q=q.join(m[['ra','dec','obs','label','sep','psf_flux','psf_flux_err']].add_prefix('w_'))
 g=match('Cliffs Gaia',q,gaia('cliffgaia',2022.442),a,d,.26)
 q=q.join(g[['source_id','sep','pmra','pmdec','parallax','parallax_error','ruwe','pc','vsky']])
 jets=pd.read_csv('../photometry/jets.csv').rename(columns={'ra_deg':'ra','dec_deg':'dec'})
 X=xy(q,a,d);dist,j=cKDTree(xy(jets,a,d)).query(X)
 q['mho']=jets.MHO.values[j];q['jet_arcsec']=dist
 u,v=np.mgrid[-16:17:2,-16:17:2];sel=(u*u+v*v>=64)&(u*u+v*v<=256)
 x=np.round(859.5-X[:,0]*4).astype(int)[:,None]+u[sel];y=np.round(436.5-X[:,1]*4).astype(int)[:,None]+v[sel]
 ok=(x>=0)&(x<1720)&(y>=0)&(y<874)
 for k in ['f770w','f1130w','f1280w','f1800w']:
  vals=np.where(ok,np.load(U/'grid.npz')[k][y.clip(0,873),x.clip(0,1719)],np.nan)
  q[k]=np.where(np.isfinite(vals).mean(1)>=.5,np.nanmedian(vals,axis=1),np.nan)
 print(q.groupby(['cls','secure'])[['w_label','source_id','pc','f770w','f1800w']].count())
 print(q.groupby(['cls','secure'])[['jet_arcsec','f770w','f1130w','f1280w','f1800w']].median())
 save('cliff_sources',q)
 cand=q[(q.cls==0)&q.secure].copy()
 root['Carina']=compact(cand.sort_values(['w_label','f770w'],ascending=False).drop(columns=['x','y','secure','cls']),8)
 root['jets']=compact(jets[['MHO','ra','dec']])
 runs=[]
 for scale in [30,60,90]:
  for k in ['f770w','f1130w','f1280w','f1800w','jet_arcsec']:
   f=q[q.secure&q[k].gt(0)&q.f200.between(5,35)].copy()
   f['cell']=np.floor(X[f.index,0]/scale)*100+np.floor(X[f.index,1]/scale)
   f['mag']=np.floor(f.f200)
   c=f[f.cls==1].groupby(['cell','mag'])[k].agg(['median','size'])
   t=f[f.cls==0].join(c,on=['cell','mag']);t=t[t['size']>=5].copy()
   t['ratio']=t[k]/t['median'];print(scale,k,len(t),t.ratio.median(),sum(t.ratio>1))
   for _,l in t.iterrows():runs.append(dict(seq=l.seq,grid_arcsec=scale,observable=k,cell=l.cell,f200_bin=l.mag,comparison_n=l['size'],control_median=l['median'],ratio=l.ratio))
 save('cliff_context',pd.DataFrame(runs))
def nearby():
 for field,src,ra,dec in [('Orion','trapez',83.81342,-5.37308),('LMC','lmc',80.46,-69.5)]:
  if field=='Orion':q=roman('Orion','F213','40y57');epoch=Time(manifest.loc[376,'time']).jyear
  else:q=pd.read_csv('records/tracked.csv').rename(columns={'ra_deg':'ra','dec_deg':'dec'});epoch=2026.91
  m=match(field,q,gaia(src,epoch),ra,dec,.17)
  cols='ra dec obs label psf_flux psf_flux_err'.split() if field=='Orion' else ['ra','dec','target']
  f=q[cols].join(m.drop(columns=['ra','dec'])).dropna(subset=['source_id']);print(field,len(f),f.pc.describe())
  save(field.lower()+'_astrometry',f);root[field]=compact(f.sort_values('pc'),8)
 h=pd.read_csv('../log/motion.csv').rename(columns={'ra_deg_J2000':'ra','dec_deg_J2000':'dec'}).drop(columns='source')
 h['mas_yr_414']=1000*h.tangential_kms/(4.74047*414);h['east']=np.sin(np.deg2rad(h.pa_deg))*h.mas_yr_414;h['north']=np.cos(np.deg2rad(h.pa_deg))*h.mas_yr_414
 save('orion_flow',h);root['flow']=compact(h,7)
def cosmos():
 a,d=150.09344,2.20572
 assert hashlib.file_digest((U/'spec.fits').open('rb'),'sha256').hexdigest() in (U/'specraw').read_text()
 s=fits.getdata('union/spec.fits',1);s=s[(abs(s['ra_corrected']-a)<.045)&(abs(s['dec_corrected']-d)<.045)]
 t=pd.DataFrame({k:s[k].tolist() for k in 'Id_specz ra_corrected dec_corrected specz flag Confidence_level survey Id_COSMOS25 ra_COSMOS25 dec_COSMOS25 photoz public_or_private'.split()}).rename(columns={'ra_corrected':'ra','dec_corrected':'dec','specz':'z'})
 q=roman('COSMOS','F158','',True)
 m=match('COSMOS',q,t,a,d,.28)
 u=q[['ra','dec','label','obs','kron_flux','kron_flux_err','psf_flags']].add_prefix('w_').join(m).dropna(subset=['Id_specz'])
 u['webb_arcsec']=3600*np.hypot((u.w_ra-u.ra_COSMOS25)*np.cos(np.radians(d)),u.w_dec-u.dec_COSMOS25)
 u['webb']=(u.Id_COSMOS25>0)&(u.webb_arcsec<.30)
 u['keep']=(u.Confidence_level>=95)&(u.z>.001)&(u.z<20)&u.webb
 print(u.groupby(['keep','webb']).size());print(u.public_or_private.value_counts())
 save('cosmos_matches',u)
 f=u[u.keep].copy().sort_values('z',ascending=False)
 f['name']='COSMOS '+f.Id_specz.astype(int).astype(str)
 c=SkyCoord(f.ra.values,f.dec.values,unit='deg').galactic;f['l']=c.l.deg;f['b']=c.b.deg
 f['d']=cos.comoving_distance(f.z.values).value/1000;f['time']=cos.lookback_time(f.z.values).value;f['kpc_arcsec']=cos.kpc_proper_per_arcmin(f.z.values).value/60
 f['emitted_um']=1.58/(1+f.z);f['dl_gpc']=f.d*(1+f.z)
 print(f[['name','z','time','survey','photoz','sep','webb_arcsec']].head())
 repeat=[]
 for obs in [370,374,411,413]:
  t2=cat(obs);t2=t2[(t2.image_flags==0)&(t2.warning_flags==0)&np.isfinite(t2.ra+t2.dec)].reset_index(drop=True)
  pair=match('Repeat '+str(obs),q,t2,a,d,.20)
  col=pair[['label','ra','dec','sep','kron_flux','kron_flux_err','obs']].copy()
  col['name']=f.name;col['snr']=col.kron_flux/col.kron_flux_err.where(col.kron_flux_err>0);col['file']=manifest.loc[obs,'name']
  repeat.append(col.dropna(subset=['label','name']))
 rep=pd.concat(repeat);save('cosmos_epochs',rep)
 ok=rep[rep.snr>=3]
 f['visits']=f.name.map(ok.groupby('name').size()).fillna(0)
 f['dates']=f.name.map(ok.groupby('name').file.apply(lambda x:manifest[manifest.name.isin(x)].time.str[:10].nunique())).fillna(0)
 print(f.dates.value_counts(),rep[rep.name=='COSMOS 452485'].iloc[:,:9],flush=True)
 save('cosmos_depth',f)
 ids={int(float(s[0])):' '.join(s[1:3]) for s in [l.split() for l in open('union/spec.list') if l[0].isdigit()]}
 save('cosmos_surveys',pd.DataFrame(ids.items(),columns=['survey','credit']))
 f['credit']=f.survey.map(ids);root['COSMOS']=compact(f,8)
if __name__=='__main__':
 cosmos();nearby();cliffs()
 save('match_controls',pd.DataFrame(stats));pack('bridges',root)
