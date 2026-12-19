from skynodes import *
from recover11 import requests11,P
q=pd.read_csv(R/'spectral_audit.csv')
q=q[q.eligible & (q.ha_um>5.10)].sort_values('ha_um',ascending=False).reset_index(drop=True)
files=list(requests11())
cat=pd.read_csv(R/'JADES.csv').set_index('Unique_ID')
def digest(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def integral(h,lo,hi,k):
 w=h['WAVELENGTH'];v=h['FLUX'+k]*1e20;e=h['FLUX_ERR'+k]*1e20
 l=w-np.gradient(w)/2;r=w+np.gradient(w)/2
 wt=np.maximum(0,np.minimum(r,hi)-np.maximum(l,lo))*1e4
 ok=np.isfinite(v)&np.isfinite(e)&(e>0)
 selected=(wt>0)&ok
 sb=ok&(((w<lo-.005)&(w>lo-.027))|((w>hi+.005)&(w<hi+.027)))
 cover=wt[selected].sum()/((hi-lo)*1e4)
 if sb.sum()<3 or cover<.92:return np.nan,np.nan,cover
 a=np.median(v[sb]);u=wt[selected]
 return np.sum(u*(v[selected]-a)),np.sqrt(np.sum((u*e[selected])**2)+u.sum()**2*1.57*np.median(e[sb])**2/sb.sum()),cover
def stretch(v):
 bg=np.nanmedian(v);d=v-bg
 noise=1.4826*np.nanmedian(abs(d))
 peak=np.nanmax(d[65:102,65:102])
 if not np.isfinite(noise) or noise<=0:return np.zeros(v.shape,np.uint8)
 return np.uint8(np.nan_to_num(255*np.arcsinh(np.clip(d/noise+.7,0,max(8,peak/noise)))/np.arcsinh(max(8,peak/noise))))
def plates():
 cut=[];prods=[];spectra=[];ins=[];comp=[];snaps=[];mosaics=[]
 for i,t in q.iterrows():
  key=t.Unique_ID;z=t.z_Spec;paths=[]
  for url,name in files[3*i:3*i+3]:
   p=P/name;paths.append(p);prods.append(dict(Unique_ID=key,url=url,product=name,sha256=digest(p)))
  a=t.ha_um;b=t.hb_um;o=t.o3_um
  line={'red':(a-.027,a+.027),'oxygen':(.496029*(1+z)-.021,o+.021),'hb':(b-.006,b+.006),'ha':(a-.006,a+.006)}
  with fits.open(paths[2]) as f:
   stamp=[];src=cat.loc[key]
   for band in ['F090W','F150W','F277W','F444W']:
    if band not in f:stamp.append(np.zeros((167,167),np.uint8));continue
    v=f[band].data.astype(float);assert v.shape==(167,167)
    w=WCS(f[band].header);x,y=w.all_world2pix(src.RA_TARG,src.Dec_TARG,0)
    ins.append(dict(Unique_ID=key,filter=band,x=float(x),y=float(y),finite=np.isfinite(v).mean(),unit=f[band].header.get('BUNIT')))
    stamp.append(stretch(v))
   snaps.append(np.hstack(stamp))
  for mode,p in [('G395M',paths[0]),('Prism',paths[2])]:
   with fits.open(p) as f:
    for d in [3,5]:
     h=f['EXTRACT%dPIX1D'%d].data
     for k in ['','_NOD2']:
      r=dict(Unique_ID=key,mode=mode,nod=2 if k else 3,pixels=d)
      for n,(lo,hi) in line.items():
       if mode=='Prism' and n in ('ha','hb'):continue
       r[n],r[n+'_err'],r[n+'_coverage']=integral(h,lo,hi,k)
      comp.append(r)
     if d==5:
      w=h['WAVELENGTH'];keep=(abs(w-a)<.055)|(abs(w-b)<.019)|((w>o-.092)&(w<o+.05))
      spectra.append(pd.DataFrame(dict(Unique_ID=key,mode=mode,wave=w[keep],flux=h['FLUX'][keep]*1e20,sigma=h['FLUX_ERR'][keep]*1e20,nod2=h['FLUX_NOD2'][keep]*1e20)))
  with fits.open(paths[1]) as f:
   w=f[3].data;stack=[]
   for nod,ext in [(3,1),(2,4)]:
    im=f[ext].data*1e20;error=f[ext+1].data*1e20
    sn=im/np.where(error>0,error,np.nan)
    strips=[];row=dict(Unique_ID=key,nod=nod)
    for nm,x in [('hb',b),('o3',o),('ha',a)]:
     j=np.argmin(abs(w-x));v=sn[:,j-16:j+17];u=np.nansum(v[:,14:19],axis=1)
     row[nm+'_row']=int(np.argmax(u));row[nm+'_sum']=np.max(u)
     v=np.nan_to_num(v,nan=-3);s=cv2.resize(np.uint8(255*np.clip((v+3)/10,0,1)),(160,112),interpolation=cv2.INTER_NEAREST)
     strips.append(s)
    stack.append(np.hstack(strips));cut.append(row)
   mosaics.append(np.vstack(stack))
 m=pd.DataFrame(comp);u=m[m['mode']=='Prism'].dropna(axis=1,how='all').set_index(['Unique_ID','pixels','nod']);h=m[m['mode']=='G395M'].set_index(u.index.names)
 r=h.join(u,lsuffix='_g',rsuffix='_p')
 r['grism_ab']=r.ha/r.hb
 r['blend_fold']=r.red_p/r.red_g;r['o_fold']=r.oxygen_p/r.oxygen_g
 r['normalized']=r.blend_fold/r.o_fold
 r['usable']=(r[['red_p','red_g','oxygen_p','oxygen_g']]>0).all(axis=1)
 r=r.reset_index().merge(q[['Unique_ID','edge','ha_um','z_Spec','balmer5','age_gyr']])
 print(r[(r.pixels==5)&(r.nod==3)][['Unique_ID','ha_um','balmer5','grism_ab','red_p','red_g','blend_fold','o_fold','normalized']].round(3).to_string(index=False))
 print(r[r.usable].groupby(['edge','pixels','nod'])[['normalized','grism_ab','blend_fold','o_fold']].median().round(3))
 print(pd.DataFrame(ins).describe());print(pd.DataFrame(cut).query('nod==3').head(7).round(2))
 spec=pd.concat(spectra)
 for n,s in [('line_windows',r),('line_frames',pd.DataFrame(prods)),('line_traces',spec),('line_slits',pd.DataFrame(cut)),('line_centers',pd.DataFrame(ins))]:save(n,s)
 for i in range(len(snaps)):pack('slit%d'%i,[jpg(snaps[i]),jpg(mosaics[i])])
 cv2.imwrite('/tmp/sets11.png',np.vstack([np.hstack([cv2.resize(x,(488,122)),cv2.resize(y[:112],(420,122))]) for x,y in zip(snaps[:7],mosaics[:7])]))
 pack('lineMode',dict(values=compact(r[['Unique_ID','nod','pixels','edge','ha_um','z_Spec','balmer5','age_gyr','grism_ab','blend_fold','o_fold','normalized','usable']],7),charts=[compact(spec[spec.Unique_ID.eq(key)].drop(columns='Unique_ID'),7) for key in q.Unique_ID]))
if __name__=='__main__':plates()
