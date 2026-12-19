from colors15 import *
def join():
 t=pd.read_csv(R/'roman_pairs.csv');a=t[['e','n']].values;out=[];summary=[];group={}
 for i,cat in enumerate(['J/ApJS/219/42/psc','J/ApJ/715/1094/mircat','J/A+A/709/A218/tablea2']):
  b=pd.read_csv(V/('mid%d.tsv'%i),comment='#',sep='\t',dtype=str,keep_default_na=False).iloc[2:].reset_index(drop=True)
  b=b.rename(columns={'[3.6]':'3.6mag','[4.5]':'4.5mag'})
  B=np.c_[(b.RAJ2000.astype(float)-ra)*3600*C,(b.DEJ2000.astype(float)-dec)*3600]
  j,r,ok=cross(a,B,.30)
  h=b.iloc[j[ok]]
  z=pd.DataFrame(dict(id=t.id.values[ok],catalog=cat,record=h.recno.astype(int).values,sep=r[ok],mag36=pd.to_numeric(h['3.6mag'],errors='coerce').values,mag45=pd.to_numeric(h['4.5mag'],errors='coerce').values,label=h.ID.str.strip().values if i==2 else '',prediction=h['Final-Class'].str.strip().values if i==2 else ''))
  out.append(z);print(cat,len(b),len(z),flush=True)
  for theta in range(0,360,45):
   shift=5*np.array([np.sin(np.deg2rad(theta)),np.cos(np.deg2rad(theta))]);summary.append([cat,theta,len(b),len(z),cross(a+shift,B,.30)[2].sum()])
  for r1 in z.itertuples():group.setdefault(str(r1.id),[]).append([cat,round(r1.sep,3),r1.label,r1.prediction])
 res=pd.concat(out);print(res[res.id.isin(reddest().id)].to_string(index=False))
 return dict(mir_match=res.round(7),mir_control=pd.DataFrame(summary,columns='catalog rotation records matches shifted'.split())),group
if __name__=='__main__':
 a,g=join()
 for k,v in a.items():save(k,v)
 pack('matches15',g)
