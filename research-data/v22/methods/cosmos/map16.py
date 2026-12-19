from stars16 import *
from silhouette16 import align
def plates():
 imgs,reg,s=align();p={}
 for k,z in imgs.items():
  cut=z[107:208,122:223]
  lo,hi=np.nanpercentile(cut,[.2,99.95])
  v=np.arcsinh(8*((cut-lo)/(hi-lo)).clip(0,1))/np.arcsinh(8)
  # Missing samples are marked blue.
  col=cv2.applyColorMap(np.uint8(np.nan_to_num(v)*255),cv2.COLORMAP_INFERNO);col[~np.isfinite(v)]=[104,46,25]
  p[k]=jpg(cv2.resize(col,(404,404),interpolation=cv2.INTER_CUBIC))
 pack('disk16',dict(img=p,radial=compact(read('disk_radial')),dips=compact(read('disk_absorption'))))
def tour():
 a=read('sky_tracks').query('day==11').copy()
 v=[]
 def add(label,ra,dec,pc,age,field,group):
  v.append([label,ra,dec,pc,age,field,group])
 for r in a.itertuples():add(r.body,r.ra,r.dec,r.au/206264.806,r.delay_s/31557600,12 if r.body=='Moon' else 43 if r.body=='Jupiter' else 55,0)
 for r in read('near').query('id in [3591,5449,919,4259]').itertuples():
  add({3591:'Proxima Centauri',5449:'Epsilon Indi A',919:'GJ 1061',4259:'Ross 867'}[r.id],r.ra,r.dec,r.d,r.d*3.261564,58 if r.id!=3591 else 9,1)
 add('Orion 114–426',83.7975-22.25*.05/3584,-5.4072222-7.25*.05/3600,390,390*3.261564,57,2)
 for r in read('light_ruler').iloc[[12,14,15,16,18,19]].itertuples():
  add(r.name if r.z!=r.z else 'Quasar J114356',r.ra,r.dec,r.angular_pc*(1 if np.isnan(r.z) else 1+r.z),r.seconds/31557600,{'Melotte 22':55,'NGC 869':55,'LMC':0,'Andromeda':16,'M74':45}.get(r.name,43),{'LMC':3,'Andromeda':3,'M74':4}.get(r.name,6 if np.isfinite(r.z) else 2))
 add('NGC 300 field',13.774655,-37.692474,2080000,2080000*3.261564,59,3)
 v=pd.DataFrame(v,columns='name ra dec pc light_yr field zone'.split()).sort_values('pc').reset_index(drop=True)
 c=SkyCoord(v.ra,v.dec,unit='deg').galactic;v['l']=c.l.deg;v['b']=c.b.deg
 bg=[]
 for i,(key,mul,n) in enumerate([('near',1,625),('galactic',1e3,720),('group',1e3,250),('volume',1e6,869),('web',1e6,1400),('deep',1e9,840)]):
  t=read(key);d='d' if key!='volume' else 'Dist'
  t=t[(t[d]>0)&t.l.notna()&t.b.notna()]
  t=t.sample(n=min(len(t),n),random_state=714)
  for r in t.itertuples():bg.append([i+1,round(r.l,4),round(r.b,4),round(np.log10(getattr(r,d)*mul*206264.806),5)])
 pack('tour16',dict(keys=compact(v,13),points=bg))
 return v
if __name__=='__main__':
 save('tour',tour());plates()
