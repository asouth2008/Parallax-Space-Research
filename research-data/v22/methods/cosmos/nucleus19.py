from ref19 import *
def pix(z,lo=None,hi=None):
 if lo is None:lo,hi=np.nanpercentile(z,[5,99.94])
 b=np.uint8(255*np.arcsinh(np.nan_to_num((z-lo)/(hi-lo)).clip(0,1)*26)/np.arcsinh(26))
 im=np.stack([b*.90,b*.98,b],axis=2).astype('uint8');im[~np.isfinite(z)]=[77,23,60]
 return jpg(im)
def move(z,M):return cv2.warpAffine(z,M,(401,401),borderValue=float('nan'))
def nucleus():
 d,warp=series()
 p=pd.read_csv(R/'nucleus_peaks.csv');base=keys('sgr','f212n')[0]
 x=p[p['product']==base][['ref_x','ref_y']].values
 q=cat(0);t0=dates[base]
 def match(epoch):
  b=q.copy();b[:,:2]-=b[:,2:4]*(t0-epoch)/35
  train=b[b[:,4]%2==0];M,n,md=align(train,x)
  return M,b,n,md
 fit=[]
 for epoch in np.arange(2002,2013.1,.25):
  M,b,n,md=match(epoch);fit.append([epoch,n,md])
 save('nucleus_epoch',pd.DataFrame(fit,columns=['epoch','pairs','med_px']))
 epoch=min(fit,key=lambda r:r[2])[0];M,b,n,md=match(epoch)
 u=transform(d[['x_b','y_b']].values,M)
 d['offset_e']=(200-u[:,0])*.035;d['offset_n']=(200-u[:,1])*.035
 d['ra']=266.416837+d.offset_e/3600/np.cos(np.deg2rad(-29.00781));d['dec']=-29.00781+d.offset_n/3600
 i,j=mutual(u,b,.48)
 for k,col in enumerate('old_e old_n table_row radius Ks rv'.split(),2):d.loc[i,col]=b[j,k]
 d.loc[i,'gap_mas']=np.linalg.norm(u[i]-b[j,:2],axis=1)*35
 d['diff']=np.hypot(d.east-d.old_e,d.north-d.old_n)
 d['held']=d.keep&(d.table_row%2==1)
 # Fourth visit is a withheld stress test, using the closest mutual position
 key=keys('sgr','f212n')[-1];w=p[p['product']==key][['ref_x','ref_y']].values
 end=d[['x','y']].values-d[['east','north']].values*(dates[key]-dates[keys('sgr','f182m')[0]])/35
 i,j=mutual(end,w,2.15)
 d.loc[i,'stress_mas']=np.linalg.norm(w[j]-end[i],axis=1)*35
 s=d[d.held];print('epoch',epoch, 'held',len(s),'kept',sum(d.keep),'matched',d[d.keep].table_row.count(),'med',s['diff'].median(),'control',np.median(np.hypot(s.east-np.roll(s.old_e,1),s.north-np.roll(s.old_n,1))), 'stress',d[d.keep].stress_mas.median())
 print(s[s['diff']<1].nlargest(6,'mu')[['track','mu','km_s','delta','diff','table_row','rv','stress_mas']].round(3))
 save('nucleus_motion',d);save('center_planes',pd.DataFrame(meta))
 imgs=[]
 for k,M in warp.items():imgs.append([k[-5:].upper(),next(r['date'][:10] for r in meta if r['key']==k),pix(move(A[k],M))])
 for k in ['sgr_f158','sgr_f184','sgr_f213']:imgs.append([k[-4:].upper(),next(r['date'][:10] for r in meta if r['key']==k),pix(A[k])])
 g=d[d.keep].sort_values('mu',ascending=False)
 pack('nucleus19',dict(images=imgs,stars=compact(g,7),epoch=epoch,median=s['diff'].median(),held=len(s),stress=g.stress_mas.median(),initial=len(d),tested=int(sum(d.screen))))
if __name__=='__main__':nucleus()
