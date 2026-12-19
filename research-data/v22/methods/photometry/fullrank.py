import numpy as np,glob,re,csv
from scipy.spatial import cKDTree
lc=dict(np.load('full.npz')); h=lc['h'];n=len(h)
v=lc
ok=(v['ds']<.08)&(v['psf_flags']==0)&(v['warning_flags']==0)&(v['image_flags']==0)&(v['nn_distance']>.45)&(v['psf_flux']>0)&(v['aper02_flux']>0)&(v['aper04_flux']>0)&(v['psf_flux']/v['psf_flux_err']>15)
ii=np.where(ok.sum(1)>=n-6)[0]
def norm(k):
 b=v[k][ii].astype(float)
 b[~ok[ii]]=np.nan
 z=-2.5*np.log10(b/np.nanmedian(b,axis=1)[:,None])
 return z-np.nanmedian(z,axis=0)
m=np.stack([norm(k) for k in ['psf_flux','aper02_flux','aper04_flux']])
r=np.nanmedian(m,axis=0)
amp=np.nanpercentile(r,90,axis=1)-np.nanpercentile(r,10,axis=1)
noise=np.nanmedian(abs(np.diff(r,axis=1)),axis=1)
scatter=np.nanmedian(abs(m-r),axis=(0,2))
score=amp/(noise+.006+scatter)
best=np.argsort(-score)
def xy(ra,d):return np.c_[(ra-80.4)*1255,(d+69.57)*3600]
pos=xy(v['ra'][:,0],v['dec'][:,0])
names=[];co=[]
for f in ['rrlyr','ecl','cep','dsct']:
 for l in open(f+'.dat'):
  q=re.search(r'(\d\d):(\d\d):(\d\d\.\d+) -(\d\d):(\d\d):(\d\d\.\d+)',l)
  if not q:continue
  a,b,c,d,e,g=map(float,q.groups())
  names.append(l.split()[0]);co.append(((a+b/60+c/3600)*15,-d-e/60-g/3600))
dd,jj=cKDTree(xy(*np.array(co).T)).query(pos)
if __name__=='__main__':
 print(len(ii),len(names),h.round(2))
 for j in best[:14]:
  i=ii[j];print(i,round(score[j],1),round(amp[j],3),round(dd[i],2),names[jj[i]],np.round(r[j,::3],2))
