from skynodes import *
h=pd.read_csv(R/'orion_flow.csv')
d0=-(5+22/60+28.5/3600);a0=15*(5+35/60+14.35/3600)
e,n=xy(h,a0,d0).T
h['projected_r']=np.hypot(e,n)
h['miss_arcsec']=abs(e*h.north-n*h.east)/h.mas_yr_414
h['back_years']=1000*(e*h.east+n*h.north)/h.mas_yr_414**2
h['pa_difference']=(h.pa_deg-np.rad2deg(np.arctan2(e,n))+180)%360-180
h['component']=np.where(h.id.str.startswith('S'),'background',np.where(h.id.str.startswith('W'),'spreading','finger'))
print(h.groupby('component')[['miss_arcsec','back_years','pa_difference']].median())
print(h.query('component=="finger"').pa_difference.abs().median())
save('orion_geometry',h)
root=json.loads(Path('assets/bridges').read_text());root['flow']=compact(h,7)
rep=pd.read_csv(R/'cosmos_epochs.csv')
root['epochs']=compact(rep.drop(columns='file'),8)
pack('bridges',root)
u=pd.read_csv(R/'cliff_sources.csv');print(u[u.secure].groupby('cls')[['f770w','f1130w','f1280w','f1800w']].median())
print(u[u.secure].groupby('cls')[['f770w','f1130w','f1280w','f1800w']].count())
print(rep.query('name=="COSMOS 414234"')[['obs','snr']])
print(u[u.secure&u.cls.eq(0)&u.w_label.notna()].f770w.count())
