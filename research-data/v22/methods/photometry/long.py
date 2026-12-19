from smooth import *
valid=ok[ii,:5].all(1)
prior=np.nanmedian(m[:,valid,:5],2)
delta=prior-np.median(m[:,valid,5:],axis=2)
spread=np.std(delta,axis=0)+np.median(np.std(m[:,valid,:5],axis=2)+np.std(m[:,valid,5:],axis=2),axis=0)
metric=abs(np.median(delta,axis=0))/(.018+spread)
ids=ii[valid][np.argsort(-metric)]
if __name__=='__main__':
 for i in list(ids[:9])+[9260,10047,3570,3522]:
  j=np.where(ii==i)[0][0];print(i,round(ts[5]['ra'][i],6),round(ts[5]['dec'][i],6),np.round(np.nanmedian(m[:,j],0),2),round(ts[5]['nn_distance'][i],2),round(ts[5]['fwhm'][i],2))
