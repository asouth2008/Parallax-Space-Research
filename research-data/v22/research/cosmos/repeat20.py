from tie20 import *
def repeat():
 t=pd.read_csv(R/'cloud_stars.csv');s=t[t['repeat']].copy();p=t[['x','y']].values
 out=[];stats=[];imgs=[]
 for band in ['184','213']:
  for chip in [10,11,2]:
   name='sgrb_wfi%02d_f%s'%(chip,band)
   k=name if band=='184' or chip!=2 else 'sgrb_f213'
   z=(frames if band=='184' else A)[k]
   q=peaks(z,2);M,n,scatter=align(p,q,35);x=transform(s[['x','y']].values,cv2.invertAffineTransform(M))
   stats.append([k,n,scatter,*M.ravel()])
   v=np.array([aperture(z,a,b) for a,b in x])
   for (id,u,w),(f,h,g,i) in zip(zip(s.id,x[:,0],x[:,1]),v):out.append([id,band,chip,k,u,w,f,h,g,i])
   im=move(z,M);imgs.append([band,chip,pix(im,4 if band=='184' else 6,75 if band=='184' else 120)])
 o=pd.DataFrame(out,columns='id band chip key x y inner sn_i outer sn_o'.split())
 save('roman_repeats',o);save('roman_ties',pd.DataFrame(stats,columns='key count median_px xx xy tx yx yy ty'.split()))
 v=[]
 for band in ['184','213']:
  b=o[o.band==band].set_index('id')
  for chip in [10,11]:
   a=b[b.chip==chip];end=b[b.chip==2]
   passed=np.minimum(a[['sn_i','sn_o']].values,end[['sn_i','sn_o']].values).min(axis=1)>10
   pos=s[['x','y']].values[passed];nn=cKDTree(pos).query(pos,k=41)[1][:,1:]
   controls=[]
   for ap in ['inner','outer']:
    q=-2.5*np.log10((end[ap]/a[ap]).values[passed]);controls.append(q-np.median(q[nn],axis=1))
   w=np.mean(controls,axis=0);sample=w[nn];mad=1.4826*np.median(abs(sample-np.median(sample,axis=1)[:,None]),axis=1)
   for k,di,du,dm,sigma in zip(s.id.values[passed],*controls,w,mad):v.append([k,band,chip,len(pos),di,du,dm,sigma,100*(10**(-.4*dm)-1)])
 c=pd.DataFrame(v,columns='id band chip n inner outer mag scatter percent'.split())
 print(c[c.id.isin([174,309,688])].round(4).to_string(index=False))
 print(c.groupby(['band','chip']).agg({'scatter':'median','n':'first'}))
 save('roman_drift',c)
 d=c.pivot(index='id',columns=['band','chip'],values='mag').dropna()
 print('common',len(d),d[(d.min(axis=1)>.1)|(d.max(axis=1)<-.1)])
 print(o[o.id.isin([174,309,688])][['id','band','chip','sn_i','sn_o']].round(1).to_string(index=False))
 pack('repeat20',dict(pix=imgs,stars=compact(s[['id','x','y']],4),tests=compact(c,6)))
if __name__=='__main__':repeat()
