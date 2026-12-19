from rank import *
import datetime as dt
time=[pq.read_schema(f).metadata[b'roman.meta.coadd_info.time_mean'].decode() for f in files]
h=np.array([(dt.datetime.fromisoformat(v)-dt.datetime.fromisoformat(time[5])).total_seconds()/3600 for v in time])
xx=np.vander(h[5:],3)
fit=r@np.linalg.pinv(xx).T@xx.T
noise=np.std(r-fit,axis=1)
change=np.ptp(fit,axis=1)
smooth=change/(.008+noise+np.mean(np.abs(a-r),axis=(0,2)))
best=np.argsort(-smooth)
if __name__=='__main__':
 for j in best[:12]:
  i=ii[j]; print(i,round(smooth[j],2),round(amp[j],2),np.round(r[j],3),round(ts[5]['ra'][i],6),round(ts[5]['dec'][i],6))
