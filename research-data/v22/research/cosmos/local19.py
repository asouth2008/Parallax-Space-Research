from tracks19 import *
def locate():
 s=pd.read_csv(R/'cloud_stars.csv');p=s[['x','y','b212']].fillna(0).sort_values('b212',ascending=False).values
 outs=[]
 for k,field,mag in [('vvv','iauname','Ksmag3'),('2mass','2MASS','Kmag'),('glimpse','GLIMPSE','4.5mag')]:
  t=pd.read_csv(V/('field'+k+'.tsv'),sep='\t',comment='#').iloc[2:].copy()
  t[mag]=pd.to_numeric(t[mag],errors='coerce');t=t.sort_values(mag)
  a=np.c_[200-(t.RAJ2000.astype(float)-266.84)*np.cos(np.radians(28.38))*3600/.11,200-(t.DEJ2000.astype(float)+28.38)*3600/.11]
  ref=p if k!='glimpse' else s[['x','y']].values
  off=np.histogramdd((a[:100,None]-ref[None,:300,:2]).reshape(-1,2),bins=[np.arange(-10.5,11)]*2)[0]
  v=np.array(np.unravel_index(gaussian_filter(off,.9).argmax(),off.shape))-10
  for rad in [2.7,2,1.7]:
   i,j=mutual(a,ref[:350,:2]+v,rad);v=np.median(a[i]-ref[j,:2],axis=0)
  print(k,v,len(i),np.median(np.linalg.norm(a[i]-ref[j,:2]-v,axis=1))*.11)
  xy=s[['x','y']].values+v
  dt,nn=cKDTree(a).query(xy)
  for r,y,n,d in zip(s.itertuples(),xy,nn,dt):
   outs.append([r.id,k,*v,len(i),266.84-(y[0]-200)*.11/3600/np.cos(np.radians(28.38)),-28.38-(y[1]-200)*.11/3600,t[field].iloc[n].strip(),d*.11,t[mag].iloc[n]])
 c=pd.DataFrame(outs,columns='id survey dx dy ties ra dec nearest separation_as mag'.split())
 print(c[c.id.isin([174,688,309])].to_string(index=False))
 save('cloud_catalogs',c)
 obj=json.load(open('assets/cloud19'));obj['catalog']=compact(c[(c.id.isin(s[s.quality].id))&(c.survey=='vvv')],7);pack('cloud19',obj)
if __name__=='__main__':locate()
