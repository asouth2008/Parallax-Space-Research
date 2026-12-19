from match17 import *
def make():
 d=collect()
 plots=[]
 for i,r in d.iterrows():
  n=int(r.host[-2:]);t=candidates(n);time=t[t.fileSetName==r.file.replace('_cat.parquet','')].exposure_start_time.item()
  d.loc[i,'date']=time
  if r.sep>.4:continue
  h=pd.read_csv(V/(str(n)+'gaia.csv'),dtype={'source_id':str});g=h[h.source_id==('2128198836827103616' if n==66 else '2128112181565948800')].iloc[0]
  dt=Time(time).jyear-2016
  d.loc[i,'offset_mas']=np.hypot((r.ra-g.ra)*3.6e6*np.cos(np.radians(g.dec))-dt*g.pmra,(r.dec-g.dec)*3.6e6-dt*g.pmdec)
  a=pd.read_parquet(V/r.file)
  x=(a.ra-r.ra)*3600*np.cos(np.radians(r.dec));y=(a.dec-r.dec)*3600
  for j,p in a[np.hypot(x,y)<6].iterrows():
   f=p.psf_flux/r.flux
   plots.append(dict(host=r.host,file=r.file,band=r.band,label=p.label,ra=p.ra,dec=p.dec,east=x[j],north=y[j],sep=np.hypot(x[j],y[j]),pa=np.degrees(np.arctan2(x[j],y[j]))%360,flux=p.psf_flux,err=p.psf_flux_err,flag=p.psf_flags,warn=p.warning_flags,image=p.image_flags,ratio=f,dm=-2.5*np.log10(f),clean=max(p.psf_flags,p.warning_flags,p.image_flags,r.flag,r.warn,r.image)==0 and f>0))
 return d,pd.DataFrame(plots)
if __name__=='__main__':
 d,p=make();save('cluster_roman',d);save('cluster_neighbors',p);print(d[d.sep<.4].offset_mas.describe());print(p[(p.sep>0)&(p.flux>1000)][['host','band','sep','pa','dm','flag','clean']].round(3).to_string(index=False))
