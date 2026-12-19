from times import *
ok=(ds<.08)&(get('psf_flags')==0)&(get('warning_flags')==0)&(get('image_flags')==0)&(get('nn_distance')>.45)&(get('psf_flux')>0)&(get('aper02_flux')>0)&(get('aper04_flux')>0)&(get('psf_flux')/get('psf_flux_err')>25)
ii=np.where(ok[:,5:].all(1))[0]
print(len(ii),ok.all(1).sum(),flush=True)
def norm(k):
 v=get(k)[ii].astype(float)
 v[~ok[ii]]=np.nan
 z=-2.5*np.log10(v/np.nanmedian(v[:,5:],axis=1)[:,None])
 return z-np.nanmedian(z,axis=0)
m=np.stack([norm(k) for k in ['psf_flux','aper02_flux','aper04_flux']])
a=m[:,:,5:]
r=np.median(a,axis=0)
# coherent change
amp=np.ptp(r,axis=1)
sm=np.std(np.diff(r,axis=1),axis=1)
score=amp**2/(sm+.02+np.mean(np.abs(a-r),axis=(0,2)))
order=np.argsort(-score)
if __name__=='__main__':
 for j in order[:14]:
  i=ii[j]; print(i,round(score[j],2),round(amp[j],2),np.round(r[j],2),round(ts[5]['nn_distance'][i],2))
