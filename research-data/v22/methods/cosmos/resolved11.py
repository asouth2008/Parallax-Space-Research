from colors11 import *
from scipy.ndimage import gaussian_filter,maximum_filter
# Locate independent local maxima in the same cutout. Do not read peak offsets as proper motions.
pairs=pd.read_csv(R/'sight_pairs.csv')
rows=[]
for b in bands:
 d=np.load(C/(b+'.npz'));V=d['V'];ix=d['ix']
 for n,p in pairs.query('angle<2').iterrows():
  i=p.i;j=p.j;v=V[i]
  a=-p.angle*np.sin(np.deg2rad(p.pa));h=-p.angle*np.cos(np.deg2rad(p.pa))
  if np.isfinite(v).mean()<.95:continue
  bg=v[(rr>1.25)&(rr<1.95)];im=gaussian_filter(np.nan_to_num(v-np.nanmedian(bg)),1)
  outer=im[(rr>1.25)&(rr<1.95)]
  scale=np.nanmedian(abs(outer-np.nanmedian(outer)))*1.4826
  peaks=(im==maximum_filter(im,5))&(im>0)
  def get(dx,dy):
   ok=peaks&(np.hypot(x-dx,y-dy)<=.22)
   if not ok.any():return [np.nan]*3
   I,J=np.unravel_index(np.where(ok,im,-np.inf).argmax(),im.shape)
   return [x[I,J],y[I,J],im[I,J]/scale]
  x1,y1,s1=get(0,0);x2,y2,s2=get(a,h)
  rows.append(dict(front=p.front,back=p.back,band=b,frame=ix[i],x_fore=x1,y_fore=y1,peak_fore=s1,x_back=x2,y_back=y2,peak_back=s2,catalog_as=p.angle,peak_as=np.hypot(x1-x2,y1-y2),both_above4=min(s1,s2)>4 and np.isfinite(s1+s2)))
t=pd.DataFrame(rows);save('pair_pixels',t)
print(t.pivot(index='back',columns='band',values='peak_as').round(2).to_string())
print(t[t.back.isin(['COSMOS 412841','COSMOS 389661','COSMOS 412616'])][['back','band','peak_fore','peak_back','peak_as','both_above4']].round(2))
a=json.loads(Path('assets/rulerData').read_text())
a['peaks']=compact(t,6);pack('rulerData',a)
# Shared smoothing is a sensitivity test, not a PSF match.
vals=[]
for b in bands:
 d=np.load(C/(b+'.npz'));V=d['V'];ix=d['ix']
 for smooth in [0,.1,.15]:
  v=gaussian_filter(V,(0,smooth/.05,smooth/.05)) if smooth else V
  for r in [.25,.4]:
   L=analyze(v,r)
   sig=L['center_minus_ring'];con=L['contrast']
   for _,p in pairs.query('angle<2').iterrows():
    i,j=p.i,p.j
    ratio=sig[j]/sig[i] if min(sig[i],sig[j])>0 else np.nan
    vals.append(dict(front=p.front,back=p.back,frame_fore=ix[i],frame_back=ix[j],band=b,smooth_as=smooth,radius=r,signal_fore=sig[i],signal_back=sig[j],contrast_fore=con[i],contrast_back=con[j],ratio=ratio))
v=pd.DataFrame(vals)
save('pair_colors',v)
w=v[v.band.isin(['F115W','F444W'])].pivot(index=['front','back','smooth_as','radius'],columns='band',values='ratio')
print(w.query('back=="COSMOS 412841"'));print(w.query('smooth_as==0 & radius==0.25'))
a['colors']=compact(v[v.smooth_as==0],6);pack('rulerData',a)
