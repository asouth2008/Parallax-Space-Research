from tie20 import *
def pair():
 obs=[];allstars=[];catalog=[];views={}
 for n in ['arches','pistol']:
  t=stars(n);reg,g=layers(n);obs+=reg;imgs=[]
  for k,(q,M,pos,year) in g.items():
   date=next(r['date'] for r in info if r['key']==k)
   w=k.startswith('jw')
   imgs.append([k,date[:16],pix(move(frames[k],M)),w])
   xy=transform(q,M)
   i,j=mutual(pos,xy,.65 if w else .55)
   for u,v in zip(i,j):
    catalog.append([n,k,t.Name.iloc[u],v+1,*xy[v],*pos[u],np.linalg.norm(xy[v]-pos[u])*(49 if w else 110)])
  ids=[k for k in g if k.endswith('f212n')]
  first=ids[0];q,M,pos,year=g[first];xy=transform(q,M);i,j=mutual(pos,xy,.55)
  d=t.iloc[i].copy();d[['x','y']]=xy[j];d['idx']=j
  d['gap']=np.linalg.norm(xy[j]-pos[i],axis=1)*49
  d['near']=cKDTree(xy).query(xy[j],k=2)[0][:,1]
  by=[]
  for k in ids[1:]:
   r,H,_,epoch=g[k];end=transform(r,H)
   u,v=mutual(xy,end,1.55)
   value=np.zeros((len(q),3))+np.nan
   value[u,:2]=(xy[u]-end[v])*49/(epoch-year);value[u,2]=r[v,2]/q[u,2]
   by.append(value[j])
  samples=np.stack(by)
  d['n']=np.isfinite(samples[:,:,0]).sum(axis=0)
  d['east_fit'],d['north_fit']=np.nanmedian(samples[:,:,:2],axis=0).T
  d['scatter']=np.nanmax(np.linalg.norm(samples[:,:,:2]-d[['east_fit','north_fit']].values[None],axis=2),axis=0)
  d['ratio']=np.nanmedian(samples[:,:,2],axis=0)
  d['err']=np.hypot(d.east_fit-d.pmRA,d.north_fit-d.pmDE)
  d['test']=d.recno%2==1
  d['use']=(d.n>=2)&(d.near>4)&(d.ratio.between(.55,1.8))&(d.scatter<3)&(d.e_pmRA<.6)&(d.e_pmDE<.6)
  d['first']=first
  d['ra_epoch']=coords[n][0]+(200-d.x)*.049/3600/np.cos(np.radians(coords[n][1]));d['dec_epoch']=coords[n][1]+(200-d.y)*.049/3600
  d['rank']=np.where(d.Pclust>=.7,'likely',np.where(d.Pclust<=.1,'field','uncertain'))
  allstars.append(d)
  v=d[d.use&d.test]
  print('TEST',n,len(d),d.use.sum(),len(v),v.err.median(),np.median(np.hypot(v.east_fit-np.roll(v.pmRA,1),v.north_fit-np.roll(v.pmDE,1))))
  print(v.groupby('rank').agg({'err':['median','size'],'pmRA':'median','pmDE':'median','east_fit':'median','north_fit':'median'}))
  views[n]=dict(images=imgs,stars=compact(d[d.use]['Name x y test Pclust pmRA pmDE east_fit north_fit scatter err gap F153M rank ra_epoch dec_epoch n'.split()],7),med=v.err.median(),count=len(v))
 save('cluster_registry',pd.DataFrame(obs,columns='field key year scale peaks train pairs med_px xx xy tx yx yy ty'.split()))
 save('cluster_matches',pd.DataFrame(catalog,columns='field key Name peak x y expected_x expected_y residual_mas'.split()))
 save('cluster_vectors',pd.concat(allstars));save('cluster_images',pd.DataFrame(info))
 pack('twins20',views)
if __name__=='__main__':pair()
