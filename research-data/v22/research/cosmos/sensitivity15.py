from binary15 import *
def check(ims):
 a=pd.read_csv(R/'optical_stars.csv');u=pd.read_csv(R/'roman_pairs.csv')
 X=a[['e','n']].values;Y=u[['e','n']].values
 j,d,m=cross(X,Y,.08)
 h=a[['ra','dec']].copy();h['rank']=np.arange(len(a))+1
 h['roman_id']=np.where(m,u.id.values[j],np.nan);h['sep_arcsec']=np.where(m,d,np.nan)
 controls=[]
 for angle in range(0,360,30):
  offset=2*np.array([np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))])
  controls.append([angle,int(m.sum()),int(cross(X+offset,Y,.08)[2].sum())])
 data=[]
 for k in ['hst','red']:
  pos=X.copy()
  if k=='red':
   t=pd.read_csv(R/'optical_controls.csv');t=t[(t['filter']=='red')&(t.r==.16)]
   y=t[['e','n']].values;j1=cKDTree(y).query(X)[1];pos=y[j1]
  for dx,dy in [(0,0),(-.025,0),(.025,0),(0,-.025),(0,.025)]:
   for r in [.12,.16,.20]:
    g,b=[aper(ims[k+v],pos+[dx,dy],r) for v in ['38','39']]
    valid=np.isfinite(g+b)&(g>0)&(b>0)
    ratio=np.where(valid,b/g,np.nan)
    z=ratio/np.nanmedian(ratio)
    data.extend([[i+1,k,r,dx,dy,z[i],np.nanmedian(ratio),int(valid.sum())] for i in range(10)])
 t=pd.DataFrame(data,columns='rank band radius dx dy ratio median n'.split())
 summary=[]
 for i,r in h[:10].iterrows():
  v=t[t['rank']==i+1]
  summary.append([None if pd.isna(r.roman_id) else int(r.roman_id),None if pd.isna(r.roman_id) else round(r.sep_arcsec,4),*[round(float(a1),4) for k in ['hst','red'] for a1 in [v[v.band==k].ratio.min(),v[v.band==k].ratio.max()]]])
 return dict(optical_stress=t,optical_match=h,optical_shift=pd.DataFrame(controls,columns='angle n shifted'.split())),summary
if __name__=='__main__':
 t,ims=reduce()
 d,s=check(ims);print(s);print(d['optical_shift'])
 for k,v in d.items():save(k,v)
 pack('stress15',s)
