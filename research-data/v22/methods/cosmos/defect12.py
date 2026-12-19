from colors11 import *
from scipy.ndimage import binary_dilation
def run():
 masks=[];rows=[];info=[];subset=[]
 for i in [410,411,412,413]:
  p=P/manifest.name[i].replace('cat.parquet','coadd.asdf')
  with asdf.open(p) as f:
   v=f['roman'];w=v['meta']['wcs']
   z=np.asarray(v['data']);wt=np.asarray(v['weight']);e=np.asarray(v['err']);context=np.asarray(v['context'])
   print(i,z[1290:1295,1931:1936].round(3),context.shape,flush=True)
   subset.append(np.stack([k[1273:1314,1913:1954] for k in (z,wt,e)]))
   for j in range(1288,1298):
    for k in range(1928,1938):
     a,b=w(float(k),float(j))
     rows.append(dict(frame=i,x=k,y=j,ra=float(a),dec=float(b),signal=z[j,k],weight=wt[j,k],err=e[j,k],context=str(context[...,j,k].ravel().tolist())))
   # Coadds share grid. Examine clear negative excursions with nonzero weight across central 4000 square.
   masks.append(np.asarray((z<0)&(wt>0)&np.isfinite(z)))
 m=np.stack(masks)
 save('coadd_pixels',pd.DataFrame(rows))
 for i,j in [(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]:
  for off in [0,-64,-32,-16,16,32,64]:
   u=m[i,500:4500,500:4500];v=m[j,500:4500,500+off:4500+off]
   info.append(dict(a=410+i,b=410+j,shift_x=off,n_a=u.sum(),n_b=v.sum(),both=(u&v).sum(),total=u.size))
 print(pd.DataFrame(info).query('shift_x==0'))
 save('coadd_overlap',pd.DataFrame(info))
 np.savez('vault12/native.npz',fields=np.stack(subset),negative=np.packbits(m,axis=-1))
if __name__=='__main__':run()
