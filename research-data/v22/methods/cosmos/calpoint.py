from detector import *
def loc(n):
 raw=(D/(n+'.hdr')).read_bytes()
 w=WCS(fits.Header.fromstring(raw[raw.index(b'XTENSION='):]))
 return w.wcs_pix2world(1024,1024,0)
def possible():
 selected=[]
 for z,group in enumerate(names):
  t=np.array([loc(n) for n in group[:8]],float)
  for k in (range(0,192,24) if z>1 else [0]):
   new=t+np.array(loc(group[k]))-t[0]
   for target in [[150.0618,2.213634],[150.092644,2.215499]]:
    r=np.linalg.norm(new-np.array(target),axis=1)*3600
    for ii in np.where(r<56)[0]:
     print(group[k+ii],round(r[ii],1),target[0])
     selected.extend(group[k+ii:k+(24 if z>1 else 32):8])
 return sorted(set(selected))
if __name__=='__main__':get(possible())
