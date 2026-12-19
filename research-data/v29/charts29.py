"""Generate publication plots using the same evidence used in Explore."""
from disk29 import *
from PIL import Image, ImageDraw,ImageFont
def charts():
 E=json.load(open(out/'evidence29'))
 gold='#ffca83';teal='#7ff4dc';ice='#9eb8dd';warm='#ff987b';blue='#64b7ff'
 def page(title,line):
  nonlocal im,d
  im=Image.new('RGB',(1160,720),'#081225');d=ImageDraw.Draw(im)
  label(45,26,title,32);label(46,74,line,20,ice)
 def label(x,y,s,n=16,col='white'):
  d.text((x,y),s,fill=col,font=ImageFont.truetype('DejaVuSans.ttf',n))
 def save(name):
  label(46,683,'PARALLAX    /    Aaron South      •      Source IDs, UTC, credits and methods in v29/FIGURES.md',16,ice)
  im.save(out/'figures'/(name+'.jpg'),quality=91)
 im=d=None
 page('M31    /    A disk seen almost edge-on','ICRS  10.68471°, +41.26875°     •     N up, east left     •     5–30 kpc reference radii')
 for id,e,n,v,r,b,p in E['disk']['points']:
  x=342-e*10;y=380-n*10
  k=3 if id.startswith('H') else 1.8
  d.ellipse((x-k,y-k,x+k,y+k),fill=warm if v>0 else blue)
 label(95,138,'NE   receding',21,warm);label(452,595,'SW   approaching',21,blue)
 label(110,365,'10 kpc',16);d.line((100,390,200,390),fill='white',width=3)
 label(666,140,'Relative to −301 km/s',23);label(666,183,'Large marks     H II regions',19);label(666,213,'Small marks     Planetary nebulae',19)
 label(666,284,'Correct side of the velocity split',18,ice)
 for i,r in enumerate(E['disk']['rows'][::3]):
  label(666,318+39*i,f"{r['tracer']}   {r['positive']} / {r['n']}      {r['speed']:.1f} km/s",23,teal)
 label(666,422,'Grouped medians • 8.5–25 kpc',18,ice)
 label(666,455,'|sin i cos θ| > 0.55   •   PA 37.7°',18,ice)
 label(666,535,'NW near is a separate dust constraint.',18,gold)
 label(666,569,'Sanders, Merrett, Corbelli & teams',17,ice)
 save('flow')
 k=E['clock'];page('Roman F129   /   Does the clock transfer?','ICRS  136.35380362°, −70.06509319°   •   1098 WFI01   •   UTC exposure starts, 2026')
 for j,(times,vals) in enumerate([(k['t'],k['v']),(k['u'],k['y'])]):
  X=lambda t:80+1000*(t-times[0])/(times[-1]-times[0])
  Y=lambda y:240+270*j-(y-np.mean(vals))*2900
  label(47,119+j*270,('18 Dec     74 measurements    /    fitted phase' if j==0 else '19 Dec     116 measurements    /    same phase, daily mean removed'),19,teal)
  for y in [-.02,0,.02]:
   h=Y(np.mean(vals)+y);d.line((80,h,1080,h),fill='#293d5e');label(27,h-10,f'{int(y*100):+d}%',15,ice)
  a,b,g=k['coeff'];T=np.linspace(times[0],times[-1],900);q=lambda t:a*np.cos(2*np.pi*t/k['P'])+b*np.sin(2*np.pi*t/k['P'])
  pred=q(T)-q(np.array(times)).mean()+np.mean(vals)
  d.line(list(zip(X(T),Y(pred))),fill=gold,width=2)
  for t,v in zip(times,vals):
   x=X(t);y=Y(v);d.ellipse((x-4,y-4,x+4,y+4),fill=teal)
  for t in range(int(times[0]/60)+1,int(times[-1]/60)+1,2):label(X(t*60)-15,340+270*j,'%02d:00'%(t%24),15,ice)
 label(47,641,'Gold     102.687 min fit    •    Gaps have no data    •    Repeated detector placement    •    NASA Roman / STScI',17,gold)
 save('phase')
if __name__=='__main__':charts()
