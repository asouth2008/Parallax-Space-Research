import base64
import json
from pathlib import Path
def get(n):return Path('assets/'+n).read_text()
def code(n):return Path(n).read_text()
d={k:get(k) for k in ['sphere'+str(j) for j in range(14)]+['stamps'+str(j) for j in range(21)]+['flowPlate'+str(j) for j in range(24)]+['haloTracks'+str(i) for i in range(14)]+['evidence25','evidence24','evidence23','sky22','probes22','check22','edge22','ring22','radio22','wave22','visitor21','pulse21','blend21','sat21','sky21','bao21','brick21','repeat20','twins20','approach20','signal20','stretch20','sky20','nucleus19','cloud19','apsides19','bands19','depth18','ring18','hosts18','bar17','cluster17','tides17','disk16','pass16','exposures16','tour16','stress15','matches15','stars15','reds15','volume15','ulx15','rings15','line14','gas14','host14','local14','rise14','giant13','space13','passages13','sensors13','whorl13','haloIndex','haloTrials','m92','pairStack','shadows','pandora','lineMode','coslink','rulerData']+['slit'+str(i) for i in range(17)]+['cosview'+str(i) for i in range(47)]+['flightRange','extraLight','pixelCheck','redCheck','orbitClock','trackPlate221','trackPlate111','beamInfo','jetInfo','traces','huntInfo','huntStamps','gravityPath','scaleLaws','plateCosmos','plateCarina','plateDust','plateOrion','bridges','planetLight','nebulae','binary','depth618','spikes','pairimages','astrometry','coretests','solarchecks']+[p.name for p in sorted(Path('assets').glob('blink*'))]+['forecast','sunspots']+[p.name for p in sorted(Path('assets').glob('sun20*'))]+['echo87','snia','sibs','host112','host262','host272','belt','m31','dwarfs','transit39','specindex','phys','moons','crab','plate1999','plate2024','g4','orbits','statevec','planets','hosts','imaging','history','dips','rotations','spirals','event','audit','fields','lens','near','disc','group','web','deep']}
d['plates24']=json.dumps({p.stem:'data:image/'+('png' if p.suffix=='.png' else 'jpeg')+';base64,'+base64.b64encode(p.read_bytes()).decode() for p in sorted(Path('figures24').iterdir()) if p.suffix in ('.png','.jpg')},separators=(',',':'))
d['plates25']=json.dumps({p.stem:'data:image/'+('png' if p.suffix=='.png' else 'jpeg')+';base64,'+base64.b64encode(p.read_bytes()).decode() for p in sorted(Path('figures25').iterdir()) if p.suffix in ('.png','.jpg')},separators=(',',':'))
import gzip
for k,v in d.items():
 if len(v)<60000:continue
 z='~'+base64.b64encode(gzip.compress(v.encode(),compresslevel=6,mtime=0)).decode()
 if len(z)<.95*len(v):d[k]=z
out=code('app.html').replace('@@INFLATE@@',code('vista/fflate.js')).replace('@@E@@',get('elements')).replace('@@T@@',json.dumps(['data:image/jpeg;base64,'+base64.b64encode(Path('assets/%d.jpg'%i).read_bytes()).decode() for i in range(9)])).replace('@@O@@',get('obs')).replace('@@DATASETS@@',''.join('<script type="application/octet-stream" id="payload-'+k+'">'+v.replace('</','<\\/')+'</script>' for k,v in d.items()))
out+='\n<script>\n'+code('scope25.js')+code('scope24.js')+code('scope23.js')+code('scope22.js')+code('scope21.js')+code('scope20.js')+code('scope19.js')+code('scope18.js')+code('scope17.js')+code('scope16.js')+code('scope15.js')+code('new14.js')+code('light13.js')+code('atlas12.js')+code('evidence11.js')+code('clock.js')+code('motionlab.js')+code('skyweb.js')+code('binary.js')+code('parallax.js')+code('bridge.js')+code('vista.js')+code('motion.js')+code('worlds.js')+code('dynamics.js')+code('render.js')+code('lens.js')+code('desk.js')+code('data.js')+"""
tex.forEach((u,i)=>{let m=new Image();m.onload=()=>{sphere(i,m);if(!active&&chosen===i&&$('photo'))ball($('photo').getContext('2d'),i,120,120,i===6?56:103)};m.src=u});
scale(0);resize();
</script></body></html>"""
Path('../Parallax.html').write_text(out)
