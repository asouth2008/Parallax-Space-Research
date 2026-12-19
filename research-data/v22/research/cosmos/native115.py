from skynodes import *
C=Path('continuum')
a=pd.read_csv(R/'repeat_pixels.csv')
f=pd.read_csv(R/'repeat_frames.csv')
b=pd.read_csv(R/'field_motion.csv',dtype={'source_id':str}).set_index('label')
obs=[];thumbs={};Y,X=np.mgrid[-54:55,-54:55]
for j in range(4):
 s=a[(a.frame==j)&(a.coverage>.90)&a.contrast.gt(4)].set_index('label')
 with fits.open(C/f.iloc[j]['product']) as h:
  z=h[1].data;w=WCS(h[1].header);scale=h[1].header['PIXAR_A2']**.5
  x,y=w.all_world2pix(b.loc[s.index].ra.values,b.loc[s.index].dec.values,0)
  for (l,t),xx,yy in zip(s.iterrows(),x,y):
   i=int(round(xx));k=int(round(yy))
   if min(i,k,z.shape[1]-i-1,z.shape[0]-k-1)<54:continue
   data=z[k-54:k+55,i-54:i+55].astype(float)
   if np.isfinite(data).mean()<.94:continue
   r=np.hypot(X,Y)*scale
   bg=data[(r>1.06)&(r<1.51)];v=data-np.nanmedian(bg)
   # Seed from centroid then remeasure using native pixels
   xc,yc=w.all_world2pix(b.loc[l].ra+t.e/3.6e6/np.cos(np.deg2rad(b.loc[l].dec)),b.loc[l].dec+t.n/3.6e6,0)
   dx=xc-i;dy=yc-k
   for _ in range(6):
    wt=np.nan_to_num(np.maximum(v,0))*np.exp(-.5*((X-dx)**2+(Y-dy)**2)*(scale/.125)**2)
    dx=np.sum(X*wt)/wt.sum();dy=np.sum(Y*wt)/wt.sum()
   d=np.hypot(X-dx,Y-dy)
   aa,dd=w.all_pix2world(i+dx,k+dy,0)
   out=dict(label=l,frame=j,x=i+dx,y=k+dy,e=(aa-b.loc[l].ra)*3.6e6*np.cos(np.deg2rad(b.loc[l].dec)),n=(dd-b.loc[l].dec)*3.6e6,sky=np.nanmedian(bg),mad=1.4826*np.nanmedian(abs(bg-np.nanmedian(bg))))
   for ap in [16,28,40,60]:
    rad=ap/100/scale;u=(d<rad+1)&(d>rad-1)
    mask=(d<=rad).astype(float)
    mask[u]=np.mean([(X[u]+a0-dx)**2+(Y[u]+a1-dy)**2<=rad**2 for a0 in np.arange(-.4,.41,.2) for a1 in np.arange(-.4,.41,.2)],axis=0)
    out['nJy'+str(ap)]=np.sum((v*mask)[mask>0])*h[1].header['PIXAR_SR']*1e15
   obs.append(out)
   thumbs[j,l]=v.astype('f')
s=pd.DataFrame(obs);save('native_pixels',s)
out=[];gt=[];picks=[]
for j,target in [(2,221),(3,111)]:
 x=s[s.frame==1].set_index('label');y=s[s.frame==j].set_index('label')
 g=b.loc[x.index.intersection(y.index)].copy()
 for k in [16,28,40,60]:
  key='nJy'+str(k);g['ratio'+str(k)]=x[key]/y[key]
 g['sn']=a[a.frame==1].set_index('label').contrast;g['sn2']=a[a.frame==j].set_index('label').contrast
 g=g[(g.sn>10)&(g.sn2>10)&(g.nn_distance>1.5)&(g.ratio40>0)&(g.ratio28>0)]
 g['sep']=np.linalg.norm(xy(g,b.loc[target].ra,b.loc[target].dec),axis=1)
 g['compact']=(g.F150W_compact>.68)&(g.F277W_compact>.54)
 g['f1']=x.nJy40;g['f2']=y.nJy40
 g['de']=y.e-x.e;g['dn']=y.n-x.n
 mov=g[(g.anyGaia16>1)&~g.test&g.source_id.isna()&(g.F150W_peaks==1)&(np.hypot(g.de,g.dn)<160)].nsmallest(60,'sep')
 v=g.loc[target,['de','dn']].values-mov[['de','dn']].median().values
 t=pd.read_csv(R/'track_fit.csv').set_index('label').loc[target];pred=t[['pm_e','pm_n']].values*(Time(f.loc[j,'date']).jyear-Time(f.loc[1,'date']).jyear)
 print(target,'native motion',v,pred,np.linalg.norm(v-pred),len(mov))
 gt.append(dict(label=target,first=1,last=j,N=len(mov),east=v[0],north=v[1],pred_e=pred[0],pred_n=pred[1],miss=np.linalg.norm(v-pred)))
 print('top',len(g),g.ratio40.median(),g.ratio40.quantile([.1,.9]))
 print(g[g.compact|g.index.isin([111,221])].sort_values('sep')[['f1','f2','sep','ratio16','ratio28','ratio40','ratio60']].round(3).to_string())
 for k in [16,28,40,60]:
  key='ratio'+str(k);r=g.loc[target,key]
  for kind,test in [('compact',g.compact),('near',g.sep<65),('all',g.sep>0)]:
   ctrl=g[test&~g.index.isin([111,221])][key].dropna();med=ctrl.median()
   out.append(dict(label=target,first=1,last=j,kind=kind,radius=k*.01,flux23=x.loc[target,'nJy'+str(k)],flux25=y.loc[target,'nJy'+str(k)],N=len(ctrl),ratio=r,median=med,relative=r/med,p16=ctrl.quantile(.16)/med,p84=ctrl.quantile(.84)/med,rank=(ctrl<r).mean()))
 picks.append(g[['f1','f2','sep','compact','ratio16','ratio28','ratio40','ratio60','de','dn','sn','sn2']].assign(target=target).reset_index())
save('native_motion',pd.DataFrame(gt));save('native_checks',pd.DataFrame(out));save('native_controls',pd.concat(picks))
print(pd.DataFrame(out).query('radius==0.4').round(4).to_string(index=False))
np.savez(C/'direct10.npz',**{str(i)+'_'+str(l):v for (i,l),v in thumbs.items()})
