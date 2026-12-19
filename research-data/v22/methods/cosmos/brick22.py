from brick21 import peaks,align,img,transform
from skynodes import *
D=Path('vault22')
def roman():
 b=pd.read_csv(R/'brick_stars.csv');ref=b[['x','y','peak']].values;v=np.arange(241)*.8;out=[];fits=[];imgs={}
 order=[]
 for folder in [Path('vault21'),D]:
  for f in folder.glob('brick_wfi*.npy'):
   r=json.load(open(f.with_suffix('.json')));order.append((r['date'],r,f))
 for dt,r,f in sorted(order):
  band=int(f.stem[-3:]);chip=int(f.stem[9:11]);k='F'+str(band)+' · '+dt[5:10]+' · WFI'+str(chip)
  a=np.load(f);z=map_coordinates(a,np.array(np.meshgrid(v,v))[::-1],order=1,cval=np.nan);p=peaks(z,1.5);M,n,sc=align(ref,p,20);print(k,n,sc)
  t=cv2.warpAffine(z,M,(241,241),borderValue=float('nan'));imgs[k]=img(t)
  fits.append([k,dt,r['digest'],r['url'],n,sc,*M.ravel()])
  for i,(x,y) in enumerate(transform(ref,cv2.invertAffineTransform(M))):
   j,h=round(y),round(x);u=z[j-6:j+7,h-6:h+7]
   if u.shape!=(13,13):continue
   X,Y=np.meshgrid(np.arange(-6,7),np.arange(-6,7));d=np.hypot(X+h-x,Y+j-y);s=u[(d>3.4)&(d<5.6)]
   if not np.isfinite(u[d<=3.1]).all() or np.isfinite(s).mean()<.75:continue
   bg=np.nanmedian(s);noise=max(.1,1.4826*np.nanmedian(abs(s-bg)))
   m,l=[np.nansum((u-bg)*np.clip(r0+.5-d,0,1)) for r0 in [1.9,2.55]]
   if min(m/3.8,l/5.2)<8:continue
   out.append([k,i+1,band,chip,int(dt[8:10])>=19,m,l])
 a=pd.DataFrame(out,columns='visit id band chip late small wide'.split());save('brick_visits',pd.DataFrame(fits,columns='visit date sha url matched medpx xx xy tx yx yy ty'.split()))
 save('brick_measures',a)
 rows=[]
 for band in [184,213]:
  t=a[a.band==band].merge(b[['id','x','y','near']],on='id');t=t[t.near>5]
  for chip in [10,11]:
   q=t[(t.chip==chip)&~t.late].merge(t[t.late],on='id',suffixes=('','2'))
   if len(q)<30:continue
   ind=cKDTree(q[['x','y']]).query(q[['x','y']],k=31)[1][:,1:];f=[]
   for k in ['small','wide']:
    g=-2.5*np.log10(q[k+'2'].values/q[k].values);f.append(g-np.median(g[ind],axis=1))
   for i,id in enumerate(q.id):rows.append([id,band,chip,f[0][i],f[1][i],100*(10**(-.2*(f[0][i]+f[1][i]))-1)])
 r=pd.DataFrame(rows,columns='id band chip small wide percent'.split());save('brick_repeat',r)
 j=r.pivot(index='id',columns=['band','chip'],values='percent').dropna();print('all',len(j));print(j.loc[j.index.intersection([22,24,38,68])]);print(j[(j.min(axis=1)>10)|(j.max(axis=1)<-10)])
 print(r[r.id.isin([22,24,38,68])].round(4).to_string(index=False))
 pack('check22',dict(imgs=imgs,measures=compact(r),coords=compact(b[b.id.isin([22,24,38,68])][['id','x','y']]),n=len(j)))
if __name__=='__main__':roman()
