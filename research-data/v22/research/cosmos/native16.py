from skynodes import *
from fetch16 import V
def measure(sample=False):
 f=np.load(V/('small.npz' if sample else 'frames.npz'));frames=pd.read_csv(R/'single_frames.csv')
 rows=[]
 for r in frames.itertuples():
  k=r.id;v=f[k];q=f[k+'q'];J=f[k+'J'];c=f[k+'c']
  y,x=np.mgrid[-13:14,-13:14]
  def rad(i,j):
   u=x+i-c[:,0,None,None];w=y+j-c[:,1,None,None]
   return np.hypot(*[J[:,a,0,None,None]*u+J[:,a,1,None,None]*w for a in [0,1]])
  d=rad(0,0)
  sky=np.nanmedian(np.where((d>=.30)&(d<.46)&((q&~80)==0),v,np.nan),axis=(1,2))
  wt=sum((rad(i,j)<.16).astype(float) for i in np.arange(-.4,.41,.2) for j in np.arange(-.4,.41,.2))/25
  flux=((v-sky[:,None,None])*wt).sum((1,2))
  dq=np.bitwise_or.reduce(np.where(wt>0,q,0),axis=(1,2))
  ok=((dq&~80)==0)&(flux>0)
  strict=(q==0)
  frac=(wt*strict).sum((1,2))/wt.sum((1,2))
  for i in range(len(v)):
   rows.append([i+1,r.band,r.visit,k,flux[i],dq[i],ok[i],frac[i],*c[i,2:]])
 a=pd.DataFrame(rows,columns='rank band visit id flux flags ok clean x y'.split())
 if sample:
  old=pd.read_csv(R/'single_flux.csv')
  a=pd.concat([a,old[old['rank']>10]]).sort_values(['id','rank']).reset_index(drop=True)
 b=[]
 for band,t in a.groupby('band'):
  m=t.pivot(index='rank',columns='id',values='flux')
  for strict in [0]:
   g=t.pivot(index='rank',columns='id',values=['ok','flags'][strict])
   use=g.eq([True,0][strict]).all(axis=1)&(m>0).all(axis=1)&(m.index>10)
   w=m.div(m.iloc[:,:2].mean(axis=1),axis=0);s=w.loc[use].median();z=w/s
   ratios=z.iloc[:,2:].mean(axis=1)/z.iloc[:,:2].mean(axis=1)
   print(band,strict,use.sum(),z.iloc[0].round(4).values,ratios.iloc[0],np.percentile(ratios[use],[16,50,84]),'brighter',(ratios[use]>ratios.iloc[0]).sum())
   for i in range(1,len(m)+1):
    b.append([i,band,strict,int(use.sum()),int(use.loc[i]),*z.loc[i],ratios.loc[i],z.loc[i].iloc[2:].min()/z.loc[i].iloc[:2].max(),z.loc[i].iloc[2:].max()/z.loc[i].iloc[:2].min()])
 print(a[a['rank']==1].round(3).to_string(index=False))
 return {'single_flux':a,'single_test':pd.DataFrame(b,columns='rank band strict n control first_A first_B last_A last_B ratio low high'.split())}
def from_sample():return measure(True)
if __name__=='__main__':
 for k,v in measure().items():save(k,v)
