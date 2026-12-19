"""Redraw the front plates using the published evidence, without mission software."""
import json,math,html,sys
from pathlib import Path
root=Path(__file__).resolve().parent
d=json.load(open(root/'evidence27'))
mint,amber,blue,white='#71e2d1','#ffbf80','#91bbf6','#eaf1fa'
def label(x,y,s,n=16,c=white,a='start'):
 return f'<text x="{x}" y="{y}" fill="{c}" font-family="system-ui,sans-serif" font-size="{n}" text-anchor="{a}">{html.escape(s)}</text>'
def start(t,sub):
 return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 546" width="1080" height="546">','<rect width="1080" height="546" rx="14" fill="#09182b"/>',label(36,38,t,24),label(36,68,sub,16,blue)]
def save(k,a,caption):
 a+= [label(36,517,caption,15,white),label(1040,517,'Parallax  /  Aaron South',14,blue,'end'),'</svg>']
 (root/'figures'/(k+'.svg')).write_text('\n'.join(a))
def dot(x,y,r,color):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}"/>'
def path(v,c,w=1,op=1):
 return f'<polyline points="'+ ' '.join(f'{x:.2f},{y:.2f}' for x,y in v)+f'" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}"/>'
s=d['cyg']['E'];u=[t for r in s['outlines'].values() for t in r]
a=start('Cygnus east   /   One footprint, two selections','314.55000°  +43.79000°   ·   18 December 2026   ·   North up, east left   ·   Same scale in both panels')
for j,title in enumerate(['F184 − F213     /     2′ cells','Gaia XP     /     position at J2016.0']):
 x0=35+j*532
 a.append(label(x0,112,title,18))
 scale=475/(max(t[0] for t in u)-min(t[0] for t in u))
 def p(x,y):return x0+8+(max(t[0] for t in u)-x)*scale,151+(max(t[1] for t in u)-y)*scale
 if not j:
  for _,x,y,n,count,m in s['cells']:
   if n<3420:continue
   i,h=p(x+59,y+59)
   a.append(f'<rect x="{i:.2f}" y="{h:.2f}" width="{118*scale:.2f}" height="{118*scale:.2f}" fill="#f49154" opacity="{min(.98,max(.06,(m+.04)/.55)):.2f}"/>')
 for pts in s['outlines'].values():a.append(path([p(*q) for q in pts+[pts[0]]],blue,1,.68))
 if j:
  for t in s['stars']:
   a.append(dot(*p((t[1]-s['ra'])*math.cos(math.radians(s['dec']))*3600,(t[2]-s['dec'])*3600),2.8,mint if t[3]<650 else amber if t[3]<950 else white))
 a.extend([path([(x0,428),(x0+120*scale,428)],white,3),label(x0+36,433,'2′'),label(x0,477,'Amber brightens as median color increases.' if not j else 'Mint <650 pc   ·   Gold 650–950 pc   ·   White ≥950 pc',16,amber if not j else mint)])
save('cygnus',a,'Roman WFI / NASA, STScI, Caltech/IPAC   ·   ESA Gaia / DPAC   ·   Zhang et al.   ·   Bailer-Jones et al.')
def panel(x0,title,xx,yy,series,labels):
 a.append(label(x0,119,title,19))
 def pos(x,y):return x0+47+380*(x-xx[0])/(xx[-1]-xx[0]),378-226*(y-yy[0])/(yy[-1]-yy[0])
 for y in yy:
  x,z=pos(xx[0],y);a.extend([label(x-8,z+5,str(y),14,blue,'end'),path([(x,z),(x+380,z)],blue,1,.19)])
 for x in xx:a.append(label(pos(x,0)[0],409,str(x),14,blue,'middle'))
 for j,(v,c) in enumerate(zip(series,[mint,amber])):
  pts=[pos(*t) for t in v];a.append(path(pts,c,2))
  a.extend(dot(*t,4,c) for t in pts);a.append(label(x0+40+195*j,462,labels[j],16,c))
a=start('Two checks on selection and time','Left   /   point-source recovery in both Webb bands      •      Right   /   WASP-4 b relative to the reference ephemeris')
z=[r for r in d['injection']['rows'] if r[0]==0 and r[2]==5]
panel(48,'Pegasus W   ·   % recovered vs F090W AB',[25,26,27,28,29,30],[0,25,50,75,100],[[(r[1],r[i][3]/8) for r in z] for i in [3,4]],['Inside 30″','Outer 30–60″'])
panel(565,'WASP-4 b   ·   seconds vs TESS sector',[0,20,40,60,80,100,110],[-120,-90,-60,-30,0],[[(r['sector'],r[k]) for r in d['clock']['rows']] for k in ['sec','pred']],['Sector median','Fit through S69'])
save('controls',a,'800 trials per region at 5σ   ·   113 transit times   ·   NASA TESS and NASA/ESA/CSA Webb via MAST')
a=start('MIRI   /   Two very different spectral tests','Left   /   native aperture flux density      •      Right   /   mean Paschen β window residual and control scatter at z = 3.519')
m=d['miri']['bands']
panel(46,'ATO J026   ·   µJy vs µm',[7.7,10,12.8,15,18],[0,40,80,120,160],[[[q['wave'],q['tests'][1]['flux']] for q in m],[[q['wave'],m[0]['tests'][1]['flux']*(7.7/q['wave'])**2] for q in m]],['Aperture 1.2″','Rayleigh–Jeans'])
z=[r for r in d['line']['rows'] if r[1:4]==[.39,3.519,.004]]
panel(565,'TN J0121   ·   µJy vs extraction index',list(range(6)),[0,15,30,45,60],[[(j,t[i]) for j,t in enumerate(z)] for i in [5,6]],['Excess','Control scatter'])
save('infrared',a,'GO 9294 and GO 7457   ·   0 combined, 1 on-source, 2–5 separate sky patches   ·   NASA/ESA/CSA Webb')
