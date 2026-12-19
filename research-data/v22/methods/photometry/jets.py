import asdf,numpy as np,glob,cv2 as c,re,csv
from astropy.coordinates import SkyCoord
out=[]
for l in open("jets"):
 m=re.match(r'\s+MHO (16\d\d)\s+(10:\S+)\s+−(58:\S+)\s+(\S+)',l)
 if m:
  k,ra,dec,pa=m.groups();s=SkyCoord(ra+' -'+dec,unit=('hourangle','deg'));out.append([k,s.ra.deg,s.dec.deg,pa.replace('◦','').replace('...','')])
h={}
for f in sorted(glob.glob('data/r01059*coadd.asdf')):
 with asdf.open(f) as af:
  a=af['roman'];w=a['meta']['wcs'];im=np.asarray(a['data'])
  for k,ra,de,_ in out:
   x,y=w.invert(ra,de)
   if not(130<x<4870 and 130<y<4870):continue
   x,y=round(float(x)),round(float(y));z=im[y-125:y+126,x-125:x+126].copy()
   h[k,f[-15:-11]]=(f,x,y,z)
with open('jets.csv','w') as file:
 wr=csv.writer(file);wr.writerow(['MHO','ra_deg','dec_deg','published_PA_deg','tile','x','y']);ims=[];save={}
 for k,ra,de,pa in out:
  if (k,'f213') not in h:wr.writerow([k,ra,de,pa,None,None,None]);continue
  f,x,y,z=h[k,'f213'];wr.writerow([k,ra,de,pa,f,x,y])
  save[k+'f213']=z;save[k+'f062']=h[k,'f062'][3]
  b=z-c.GaussianBlur(z,(0,0),12)
  v=np.nanmedian(abs(b-np.nanmedian(b)))
  pic=np.clip(75+44*np.arcsinh((b-np.nanmedian(b))/(v*2)),0,255).astype('uint8')[::-1].copy()
  c.putText(pic,k,(6,23),0,.7,255,2);ims.append(c.resize(pic,(175,175)))
 np.savez_compressed('cut/jets.npz',**save)
 while len(ims)%5:ims.append(np.zeros_like(ims[0]))
 c.imwrite('jets.png',np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)]))
