"""Draw annotated comparison plots from released previews and measurements."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,sys,math
root=Path(__file__).resolve().parent
F=root/'figures'
if not F.exists():F=root.parent/'cosmos'/'figures30'
e=json.loads((root/'evidence30' if (root/'evidence30').exists() else root.parent/'cosmos/assets/evidence30').read_text())
def label(x,y,s,color='white',sz=17):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans.ttf',sz),fill=color)
def tile(x,name,gas=False):
 a=Image.open(F/(name+'.webp')).convert('RGBA').resize((324,324))
 if gas:a.alpha_composite(Image.open(F/'gas.webp').resize((324,324)))
 canvas.paste(a,(x,78))
def ring(x,y,r,col):d.ellipse((x-r,y-r,x+r,y+r),outline=col,width=2)
for lens in [0,1]:
 canvas=Image.new('RGB',(1050,496),'#08131e');d=ImageDraw.Draw(canvas);c='#76e9df';z='#ffc888'
 label(20,10,'J1331    /    Light paths and stellar motion' if lens else 'M51    /    Does the lane trace molecular gas?',c,24)
 if lens:
  tile(20,'lens');tile(362,'blue')
  label(20,49,'Hubble    ·    I   V   B');label(362,49,'F450W   /   foreground removed')
  ring(524,240,324*.91/4,z)
  for r in e['points']:
   x,y=524-r['east']*81,240-r['north']*81
   ring(x,y,10,c);label(x+11,y-19,r['image'],c)
  label(714,49,'Keck    /    major axis    ·    km/s')
  d.line((712,240,1030,240),'#98a7bd');d.line((870,80,870,402),'#98a7bd')
  for v in e['slit']:
   x,y,err=870+v['R']*15,240-.64*v['V'],.64*v['dV']
   d.line((x,y-err,x,y+err),'white',2);ring(x,y,4,c if v['V']<0 else z)
  label(726,85,'+200');label(950,365,'−200')
  label(730,244,'−8″');label(984,244,'+8″')
  label(20,410,'4″ square   ·   approximate A–D apertures in cyan, 0.91″ lens fit in gold   ·   slit signs reverse near ±2″',z)
  label(20,441,'ICRS 202.91800°  +36.46999°    /    NASA, ESA, STScI    ·    Trick et al.   ·   Dutton et al.',c,15)
 else:
  for x,k,s in [(20,'lane','Roman    /    F158 to F062'),(362,'color','Ring-relative color    +    CO'),(704,'heat','Webb    /    21   11.3   7.7 µm   +   CO')]:
   tile(x,k,x!=20);label(x,49,s)
   ring(x+190,108,7,'white');d.line((x+13,385,x+71,385),'white',3)
  label(20,410,'White marker  202.467038°  +47.201333°    ·    10″ bar    ·    CO  75 cyan, 150 gold K km/s    ·    low support shaded',z,16)
  label(20,441,'NASA, ESA, CSA, STScI, Caltech/IPAC    /    PAWS + IRAM    ·    Schinnerer, Pety et al.',c,15)
 label(20,467,'PARALLAX    /    Aaron South    ·    v30                                    N up    ·    E left    ·    display stretches differ','#90abc3',14)
 canvas.save(Path(sys.argv[1])/('j1331.jpg' if lens else 'm51.jpg'),quality=89,optimize=True)
