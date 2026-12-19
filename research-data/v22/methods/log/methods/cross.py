exec(open("check.py").read().split('for x,y in')[0])
import csv
u={}
for f in ['des4','des5']:
 for l in open(f):
  if l.startswith('DESJ'):u[l[18:28]]=(float(l[29:39]),float(l[40:50]),l[:17])
 print(f,len(u))
c=SkyCoord([r[:2] for r in u.values()],unit='deg')
for x,y in [(19238,5206),(20573,2197)]:
 r=SkyCoord(*sky(x,y),unit='deg');d=r.separation(c);print(d.min(),list(u.values())[d.argmin()])
for field in ['A','F']:
 if field=='F':from locf import w,M,T
 xx,yy=w.all_world2pix(c.ra.deg,c.dec.deg,0)
 z=((xx+(2999-yy)*1j-T)/M)*(25 if field=='A' else 23.259)+12+12j
 a=np.load('a.npy' if field=='A' else 'f.npy',mmap_mode='r')
 for i in np.where((z.real>120)&(z.real<a.shape[1]-120)&(z.imag>120)&(z.imag<a.shape[0]-120))[0]:
  x,y=int(z[i].real),int(z[i].imag)
  h=a[y-100:y+100,x-100:x+100]
  if h.mean()>1:
   print(field,list(u.values())[i],x,y)
   import cv2
   cv2.imwrite(f'des-{field}-{x}.png',h)
