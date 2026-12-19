from colors11 import *
def repeats():
 out=[]
 for col,i in [('F106',410),('F158',411)]:
  v=np.load(C/('R%d.npy'%i))[:470]
  w=np.load(C/(col+'.npz'))['V']
  for a in [.25,.4]:
   s=analyze(v,a);t=analyze(w,a)
   r=q[['name','z']].copy()
   r['band']=col;r['radius']=a;r['first']=i;r['second']=i+2
   for k,d in [('a',s),('b',t)]:
    r[k]=d['center_minus_ring'];r['contrast_'+k]=d['contrast']
   r['keep']=(r.contrast_a>=5)&(r.contrast_b>=5)
   r['change_mag']=np.where((r.a>0)&(r.b>0),-2.5*np.log10(r.b/r.a),np.nan)
   z=r[r.keep].change_mag
   r['median']=z.median();r['scale']=np.median(abs(z-z.median()))*1.4826
   r['rank_abs']=abs(z-z.median()).rank(ascending=False)
   bright=np.log(np.sqrt(r.a*r.b))
   r['peers_at_least_as_extreme']=np.nan
   for j in z.index:
    idx=(bright[z.index.drop(j)]-bright[j]).abs().nsmallest(50).index
    r.loc[j,'peers_at_least_as_extreme']=(abs(z[idx]-z.median())>=abs(z[j]-z.median())).sum()
   print(col,a,len(z),z.median(),r.scale.iloc[0],z.quantile([.05,.95]).values)
   print(r.loc[r.name.isin(['COSMOS 389894','COSMOS 412841']),['name','contrast_a','contrast_b','keep','change_mag','rank_abs']])
   print(r[r.keep].nsmallest(3,'rank_abs')[['name','change_mag','contrast_a','contrast_b']])
   out.append(r)
 t=pd.concat(out)
 save('repeat_control',t)
 d=json.loads(Path('assets/pairStack').read_text())
 targets=pd.read_csv(R/'sight_pairs.csv').iloc[:10]
 d['repeats']=compact(t[t.name.isin(set(targets.front)|set(targets.back))],6)
 d['counts']={col+str(int(rad*100)):int(g.keep.sum()) for (col,rad),g in t.groupby(['band','radius'])}
 pack('pairStack',d)
if __name__=='__main__':repeats()
