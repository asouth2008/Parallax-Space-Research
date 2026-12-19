from measure15 import *
def match():
 cat=pd.read_csv(R/'wfi_catalog.csv')
 y,x,z=[cat[cat.band==b].reset_index(drop=True) for b in ['f062','f158','f184']]
 A,B,C=[a[['e','n']].values for a in [x,y,z]]
 j,d,good=cross(A,C,.10);k,h,valid=cross(A,B,.12)
 print('total',len(A),len(B),len(C),'matches',good.sum(),(valid&good).sum())
 t=x.rename(columns={'psf_flux':'f158','psf_flux_err':'err158'}).drop(columns='band');t['f184']=z.psf_flux.values[j];t['err184']=z.psf_flux_err.values[j];t['d184']=d
 t['f062']=np.where(valid,y.psf_flux.values[k],np.nan);t['err062']=np.where(valid,y.psf_flux_err.values[k],np.nan);t['d062']=np.where(valid,h,np.nan)
 t=t[good].copy();t['color']=-2.5*np.log10(t.f158/t.f184);t['mag']=31.4-2.5*np.log10(t.f158)
 t['sep']=np.hypot(t.e-.16,t.n+.08);t=t.sort_values('sep').reset_index(drop=True)
 t['id']=np.arange(1,len(t)+1)
 t['colorerr']=1.08574*np.hypot(t.err158/t.f158,t.err184/t.f184)
 print(t.head(3).round(5).to_string(index=False))
 q=t[(abs(t.mag-t.mag[0])<.5)&(t.colorerr<.1)]
 print('same mag',len(q),'redder',(q.color>q.color[0]).sum());print(t[t.f062.notna()].nlargest(3,'color')[['ra','dec','color','mag']])
 n=[]
 for angle in np.arange(0,360,30):
  for off in [2,5]:
   n.append([angle,off,int(cross(A+off*np.array([np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))]),C,.10)[2].sum())])
 ctrl=pd.DataFrame(n,columns='pa shift n'.split());print(ctrl.n.describe())
 return {'roman_pairs':t.round(9),'roman_offset':ctrl}
def clock():
 t=pd.read_csv(R/'sky_tracks.csv');rows=[]
 for i,r in t[t.day==11].iterrows():
  rows.append([r.body,'sun',r.ra,r.dec,r.au/206264.806,r.delay_s,None])
 for k,f,fac,names in [('near','near',1,['Proxima Centauri','Barnard’s Star']),('disc','galactic',1000,['Melotte 22','Melotte 25','NGC 2244','NGC 869']),('group','group',1000,['LMC','Andromeda','NGC 300']),('deep','deep',1e9,['SDSS J114356.35+025954.7'])]:
  d=pd.read_csv(R/(f+'.csv'))
  for r in d[d.name.isin(names)].itertuples():
   pc=r.d*fac;z=r.z if k=='deep' else None
   rows.append([r.name,k,r.ra,r.dec,pc/(1+z) if z else pc,(r.time*1e9 if z else pc*3.261564)*31557600,z])
 rows.append(['M74','phangs',24.173958,15.783667,9840000,9840000*3.261564*31557600,None])
 return pd.DataFrame(rows,columns='name family ra dec angular_pc seconds z'.split()).sort_values('seconds')
if __name__=='__main__':
 t=match();t['light_ruler']=clock()
 for k,a in t.items():save(k,a)
 a=t['roman_pairs'];print(len(a))
 pack('stars15',dict(stars=compact(a[['id','e','n','mag','color','f062','f158','f184','colorerr']],4),clock=compact(t['light_ruler'],8)))
