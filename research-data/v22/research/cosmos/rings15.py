from skynodes import *
def compute():
 rows=[];fitsout=[]
 centers=pd.read_csv(R/'line_sources.csv')
 target=6562.79*(1+(1057-461.672)/299792.458)
 for i,o in centers.iloc[:2].iterrows():
  with fits.open('vault14/'+o.file) as f:
   h=f[1].header;z=f[1].data;w=h['CRVAL3']+h['CD3_3']*(np.arange(z.shape[0])+1-h['CRPIX3'])
   y,x=np.indices(z.shape[1:]);r=np.hypot(x-o.centroid_x,y-o.centroid_y)*.2
   sel=(w>6545)&(w<6619);wave=w[sel]
   fit=pd.read_csv(R/'line_fits.csv').query('file==@o.file')
   ab,ha,ni=fit.center_A;sa,sh,sn=fit.sigma_A
   bell=lambda mu,s:np.exp(-.5*((wave-mu)/s)**2)
   for j in range(5):
    q=(r>=j*.4)&(r<(j+1)*.4);spec=np.nanmean(z[sel][:,q],axis=1)
    for mode in range(3):
     t=(wave-6580)/40
     cols=[np.ones(len(t)),t,bell(ab,sa),bell(ha,sh),bell(ni,sn)+.34*bell(ni*6548.05/6583.45,sn)]
     if mode>=1:cols.append(t*t)
     if mode>=2:cols.append(bell(ab,5))
     A=np.array(cols+[bell(target,3.46)]).T
     b=np.linalg.lstsq(A,spec,rcond=None)[0]
     model=A@b
     rms=np.sqrt(np.mean((spec-model)**2))
     fitsout.append([i,j,mode,q.sum(),b[0],b[2],b[3],b[4],b[-1],rms,target])
     if mode==2:
      for l,v,s in zip(wave,spec,model):rows.append([i,j,l,v,s])
 d=pd.DataFrame(fitsout,columns='night ring model pixels continuum absorption gas_h gas_n broad rms wave'.split())
 print(d.query('model==2').round(2).to_string(index=False));print(d.groupby('ring').broad.agg(['min','max']))
 return dict(ring_test=d,ring_data=pd.DataFrame(rows,columns='night ring wave measured fitted'.split()))
if __name__=='__main__':
 a=compute()
 for k,v in a.items():save(k,v)
 pack('rings15',{k:compact(v) for k,v in a.items()})
