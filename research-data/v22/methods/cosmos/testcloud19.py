from tracks19 import *
def check():
 d=pd.read_csv(R/'cloud_stars.csv');s=d[d['repeat']].copy();pos=s[['x','y']].values
 # Nearby controls are selected in position only. No brightness-change cuts beyond the shared repeat screen.
 out=[]
 for f in ['212','480','21310','21311','213']:
  a=f in ['212','480'];u=s if a else s[s[[k+v for k in ['b210','b'+f] for v in ['s','ws']]].min(axis=1,skipna=False)>10]
  w=cKDTree(u[['x','y']].values).query(u[['x','y']].values,k=41)[1][:,1:]
  g=[]
  for b in (['a','b'] if a else ['']):
   for t in ['','w']:
    v=-2.5*np.log10(u['b'+f+b+t]/u[('b'+f if a else 'b210')+t]).values
    g.append(v-np.median(v[w],axis=1))
  g=np.array(g);m=np.median(g,axis=0);b=m[w];mad=np.median(abs(b-np.median(b,axis=1)[:,None]),axis=1)*1.4826
  out.extend([[k,f,len(m),y,i,j,t] for k,y,i,j,t in zip(u.id,m,g.min(axis=0),g.max(axis=0),mad)])
 c=pd.DataFrame(out,columns=['id','comparison','sample','mag','low','high','local_scatter'])
 print(c[c.id.isin([174,688])].round(4))
 save('cloud_controls',c)
 a=c.pivot(index='id',columns='comparison',values='mag').dropna()
 print(len(a),a.corr().round(2));print(a[(a.abs()>.1).all(axis=1)].round(3).head(12))
 obj=json.load(open('assets/cloud19'));obj['checks']=compact(c,5)
 pack('cloud19',obj)
if __name__=='__main__':check()
