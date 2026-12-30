"""M33, fixed visual center and rings before scoring other bands. Descriptive spatial comparisons."""
from fields31 import *
def main():
 p=next(R.glob('jw09622-o009*f770w.meta'));r=json.load(open(p))
 ra=r['ra']+.64/3600/np.cos(np.deg2rad(r['dec']));dec=r['dec']-4.08/3600
 raw={};T=[];scores=[];print('center',ra,dec)
 for k,psf in zip(['770w','1000w','2100w'],[.27,.33,.67]):
  z=sw('jw09622-o009*f'+k,n=375)[0]
  raw[k]=z;sm=smooth(z,np.sqrt(.95**2-psf**2)/.1884,.94)
  print(k,np.isfinite(sm).mean())
  def measure(cx,cy,radius=9):
   yy,xx=(np.indices((401,401))-200)*.08
   m=sm[cy-200:cy+201,cx-200:cx+201]
   rho=np.hypot(xx,yy);pa=np.mod(np.arctan2(-xx,-yy)*6/np.pi,12).astype(int)
   median=lambda lo,hi:[np.nanmedian(m[(rho>=lo)&(rho<hi)&(pa==i)])for i in range(12)]
   u=np.array([median(t-1.5,t+1.5) for t in [radius-4.5,radius,radius+4.5]])
   delta=u[1]-(u[0]+u[2])*.5
   return u,delta
  for r0 in [9,8,10]:
   u,v=measure(367,426,r0)
   for i in range(12):T.append(dict(band=k,radius=r0,pa=i*30,inside=u[0,i],rim=u[1,i],outside=u[2,i],rise=v[i]))
   if r0==9:
    ctrl=[np.median(measure(x,y)[1])for y in range(205,548,55) for x in range(205,548,55)if np.hypot(x-367,y-426)>88]
    row=dict(band=k,n=int(sum(v>0)),strong=int(sum(u[1]>np.maximum(u[0],u[2]))),contrast=np.median(v),ctrl=len(ctrl),ge=int(sum(np.array(ctrl)>=np.median(v))),iq=np.percentile(v,[25,75]).tolist(),values=v.tolist())
    print('rise',row)
    scores.append(row)
  q=sm[426-200:427+200,367-200:368+200]
  save([q]*3,'rim'+k,330,81)
 save([raw[b] for b in ['2100w','1000w','770w']],'tri',396,85)
 table('shell.csv',T);dump('shell.json',dict(ra=ra,dec=dec,scores=scores))
if __name__=='__main__':main()
