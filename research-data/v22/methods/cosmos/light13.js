function nav13(){return '<div class="row sky13">'+['One sky','Jupiter crossing','Roman detectors','M74 dust','Supernova','Gas maps','Dust and gas','Earth view','Split spectrum'].map((s,j)=>'<button '+(lab===42+j?'class=on':'')+' onclick="openField('+(42+j)+')">'+s+'</button>').join('')+'</div>'}
function glow13(g,x,y,r,color){
 let a=g.createRadialGradient(x,y,0,x,y,r);a.addColorStop(0,color+'aa');a.addColorStop(.25,color+'35');a.addColorStop(1,color+'00');g.fillStyle=a;g.fillRect(x-r,y-r,r*2,r*2)
}
function crosshair13(g,x,y,r,c){
 g.strokeStyle=c;g.lineWidth=2;g.beginPath();g.arc(x,y,r,0,2*pi);g.stroke()
}
let centerTime13=102;
function crossing13(){
 let db=load('giant13'),t=rowObjects(db.track),q=db.name;
 tab(nav13()+`<div class=ey>December 7, 2027 · Geocentric prediction</div><h2>Jupiter crosses a quasar</h2>
 <p>The quasar is fixed on the sky. Watch Jupiter pass across its direction, or drag the clock to either side of the encounter.</p>`+scopeCanvas('giantView',1000,700)+
 `<div class=row><button id=run13>Play crossing</button><button id=mid13>Closest approach</button><strong id=clock13></strong></div>
 <input type=range id=scrub13 min=0 max=180 step=1 style="width:100%;margin-top:15px" aria-label="Minutes after 04:00 UTC"><div class=line><small>04:00 UTC</small><small>07:00 UTC</small></div>
 <p>North is up. East is left. Jupiter’s texture and lighting are illustrative. Solid and dotted circles bound the projected limb using equatorial and polar radii. The crosshair follows the hidden source.</p>
 <div class=row><button onclick="level(0,'Jupiter')">Jupiter in 3D ↗</button><button id=deep13>Quasar in 3D ↗</button><button onclick="when14=centerTime13;openField(49)">View from Earth ↗</button><button id=pairSky13>One sky ↗</button></div>`,
 `<div class=ey>SDSS / Plate 4766 · Fiber 170</div><h2>${q}</h2><div id=instant13></div>`+
 stat('Closest approach','05:42 UTC · 3.48″')+stat('Limb bounds','16.72″ – 17.88″')+stat('Inside smaller disk','04:40 – 06:43 UTC')+stat('Quasar redshift','3.417')+stat('Light lookback','11.94 billion yr')+stat('i magnitude','19.41')+
 `<p>Even allowing 1.60″ for a shift from Earth’s center to its surface, the sightline crosses well inside Jupiter. Local timing, horizon and glare depend on the observing site. These are geometric estimates.</p><h3>Light from the background source</h3>`+scopeCanvas('qso13',780,410)+
 `<p>The SDSS spectrum is binned to 1 nm. The gold marks show where hydrogen Lyman α and ionized carbon features would fall at the catalog redshift. Line shapes can shift their observed peaks.</p>
 <details><summary>How this was checked</summary><p>We screened JPL DE440s system positions against the atlas. We then used one-minute Horizons positions for Jupiter’s center and verified the quasar against three reductions of one SDSS observation. The nominal position is 175.984812°, +2.998551°. This check uses light-time corrected astrometric directions. Individual contact times also depend on limb geometry.</p>
 <a href="https://ssd.jpl.nasa.gov/horizons/" target="_blank" rel="noopener">JPL Horizons ↗</a> · <a href="https://skyserver.sdss.org/dr17/VisualTools/quickobj?ra=175.984812&dec=2.998551" target="_blank" rel="noopener">SDSS ↗</a></details>`);
 $('deep13').onclick=()=>level(5,q);$('pairSky13').onclick=()=>{custom13=null;groupPick13="all";eventPick13=events13().findIndex(r=>r.name===q&&r.body==='Jupiter');openField(42)};
 let {g,cv,say,line,dot}=tenPlot('giantView'),time=$('scrub13'),btn=$('run13'),play=false;
 function draw(){
 let r=t[centerTime13],m=15.6,x=500-m*r.east,y=350-m*r.north,R=m*r.eq;
 g.fillStyle='#050b17';g.fillRect(0,0,1000,700);
 for(let i=-3;i<=3;i++){line(0,350+i*156,1000,350+i*156,'#19283a');line(500+i*156,0,500+i*156,700,'#19283a')}
 for(let i=1;i<t.length;i++)line(500-m*t[i-1].east,350-m*t[i-1].north,500-m*t[i].east,350-m*t[i].north,'#62758a',2);
 g.save();g.translate(x,y);g.scale(1,r.polar/r.eq);ball(g,5,0,0,R);g.restore();
 crosshair13(g,x,y,R,'#ecbd848a');g.setLineDash([5,8]);crosshair13(g,x,y,r.polar*m,'#ffe6c7a8');g.setLineDash([]);
 let state=r.sep<r.polar?'Inside disk':r.sep<r.eq?'Limb range':'Outside disk';
 if(r.sep>r.eq){glow13(g,500,350,45,'#71ffe7');dot(500,350,'#eeffff',5)}
 crosshair13(g,500,350,17,'#7dffe5');for(let j of [-1,1]){line(500+j*20,350,500+j*35,350,'#7dffe5',3);line(500,350+j*20,500,350+j*35,'#7dffe5',3)}
 say(state,26,44,'#80f3d8',29);say(r.utc.slice(-5)+' UTC',787,44,'#ffdaab',29);
 line(30,652,30+10*m,652,'#fff',3);say('10″',201,661,'#ddd',25);say('Earth center',775,661,'#b6cede',26);
 time.value=centerTime13;$('clock13').textContent=r.utc.slice(-5)+' UTC';
 html('instant13',stat('Separation now',fmt(r.sep,2)+'″')+stat('Jupiter distance',fmt(r.au,4)+' AU')+stat('One-way light time',fmt(r.light_minutes,2)+' min'))
 }
 function halt(){play=false;btn.textContent='Play crossing'}
 function tick(){if(!play||!cv.isConnected)return;centerTime13++;draw();if(centerTime13>=180)halt();else setTimeout(tick,68)}
 btn.onclick=()=>{if(play)return halt();if(centerTime13>=180||centerTime13===102)centerTime13=0;play=true;btn.textContent='Pause';tick()};
 time.oninput=()=>{halt();centerTime13=+time.value;draw()};$('mid13').onclick=()=>{halt();centerTime13=102;draw()};draw();
 let p=tenPlot('qso13'),b=db.spec,yy=b.map(r=>r[1]).sort((a,b)=>a-b),hi=yy[Math.floor(yy.length*.995)],lo=Math.min(0,yy[Math.floor(yy.length*.01)]),X=x=>42+700*(x-350)/700,Y=v=>327-235*clamp((v-lo)/(hi-lo),0,1);
 for(let nm of [400,600,800,1000]){p.line(X(nm),70,X(nm),341);p.say(nm+'',X(nm)-26,378)}
 p.say('nm',730,378);p.line(42,Y(0),742,Y(0));
 for(let j=1;j<b.length;j++)if(b[j][0]-b[j-1][0]<4)p.line(X(b[j-1][0]),Y(b[j-1][1]),X(b[j][0]),Y(b[j][1]),'#71d8d1',2);
 for(let [name,z] of [['Lyα',121.567],['C IV',154.9],['C III]',190.9]]){let x=X(4.417*z);p.line(x,65,x,338,'#f7cd8988',2);p.say(name,x-23,47,'#ffd096',26)}
}
let detector13=411;
function sensor13(){
 let a=load('sensors13'),items=rowObjects(a.meta),r=items.filter(u=>u.frame===detector13),ix=2*(detector13-410);
 tab(nav13()+`<div class=ey>Roman · COSMOS 388757</div><h2>Trace a signal to the detector</h2>
 <div class=row>${['F106 · first','F158 · first','F106 · later','F158 · later'].map((s,i)=>'<button '+(detector13===410+i?'class=on':'')+' onclick="detector13='+(410+i)+';sensor13()">'+s+'</button>').join('')}</div>`+
 scopeCanvas('sensorCv',970,594)+`<p>Both detectors saw the same sky location during separate exposures. The circles mark the suspect direction on each native 21 × 21 pixel cutout. Detectors have distinct orientations. Coral marks pixels with the HOT flag. The stretch is fixed across all eight exposures.</p><div class=row><button id=prior13>Test the coadd mask ↗</button><button onclick="openCos11('COSMOS 388757')">Webb comparison ↗</button></div>
 <h3 style="margin-top:24px">A control across the field</h3>`+scopeCanvas('bars13',960,256)+
 `<p>Of 2,967 locations negative in both filters, 2,942 fall within 0.85 detector pixel of a HOT flag in both. Moving the test by eight detector columns leaves 35 or 36 matches. Neighboring pixels share information.</p>`,
 `<div class=ey>December 7, 2026 · Level 2</div><h2>What changed?</h2>`+
 r.map(o=>'<h3>'+o.detector.toUpperCase()+'</h3>'+stat('Exposure begins',o.start.slice(11,19)+' UTC')+stat('Detector x, y',o.x+', '+o.y)+stat('Pixel count rate',fmt(o.signal,3)+' DN/s')+stat('Quality value',o.dq===2048?'2048 · HOT':o.dq+'')+stat('0.25″ signal',fmt(o.signal25,4))+stat('With flag mask',fmt(o.clean25,4))+'<br>').join('')+
 `<p>The aperture means are background-subtracted in MJy/sr. Masking drops interpolated samples touched by HOT or DO_NOT_USE pixels. Apertures lose unequal areas. These estimates illustrate sensitivity.</p>
 <p>WFI01 pixel (2763, 1052) was strongly negative in the first visit through both filters. The second pointing placed that direction on other pixels. This explains a substantial part of the apparent brightening. Intrinsic variability remains unconfirmed.</p>
 <a href="https://roman-pipeline.readthedocs.io/en/1.1.0/roman/dq_init/reference_files.html" target="_blank" rel="noopener">Roman quality flags ↗</a>`);
 $('prior13').onclick=()=>{openField(40);audit12()};
 let {g,say}=tenPlot('sensorCv');
 for(let k=0;k<2;k++){
 let x=28+k*480,y=74,b=a.images[ix+k],o=r[k];say(o.detector.toUpperCase(),x,46,'#dfeefa',30);
 for(let j=0;j<21;j++)for(let i=0;i<21;i++){
 let h=clamp((b.z[j][i]-260)/520,0,1);g.fillStyle=b.q[j][i]&2048?'#ff775a':'rgb('+Math.round(231*h)+','+Math.round(247*h)+','+Math.round(24+228*h)+')';g.fillRect(x+20*i,y+20*(20-j),20,20)}
 crosshair13(g,x+210+(o.x0-o.x)*20,y+210-(o.y0-o.y)*20,29,'#91ffdb');
 say(o.dq===2048?'Flagged hot pixel':'No flag at center',x,548,o.dq===2048?'#ffa483':'#9cf6da',30)
 }
 let b=tenPlot('bars13');
 for(let [i,s,v] of [[0,'Sky position',2942],[1,'−8 columns',36],[2,'+8 columns',35]]){b.say(s,18,i*76+59,'#bdd1e5',28);b.g.fillStyle='#1d2b44';b.g.fillRect(252,37+i*76,560,22);b.g.fillStyle=i?'#f1b47e':'#6fe1d5';b.g.fillRect(252,37+i*76,v/2967*560,22);b.say(v+'',835,59+i*76,'#fff',29)}
}
let orbitData13,eventPick13=-1,groupPick13='all',bodyPick13='Jupiter',spaceCache13,spaceAngle13=.61,spaceTilt13=.36,spaceMag13=1,custom13=null;
function ephem13(){
 if(!orbitData13){let a=load('passages13');orbitData13={events:rowObjects(a.events),earth:a.earth,daily:rowObjects(a.daily)}}
 return orbitData13
}
function events13(){return ephem13().events}
function enter13(f,i){custom13=object13(f,i);openField(42)}
function object13(f,i){
 let fam=['sun','near','disc','group','web','deep'],v;
 if(f==='phangs')return {family:f,name:'M74 · NGC 628',ra:24.173958,dec:15.783667,pc:9840000};
 if(f==='halo')v=halo12().items[i];
 else if(f==='cosmos'){let r=cos11()[i];v={...r,ra:r.w_ra,dec:r.w_dec}}
 else{let d=load(f);v=Object.fromEntries(d.columns.map((s,j)=>[s,d.data[i][j]]))}
 return {...v,family:f,idx:i,pc:v.d*({near:1,disc:1e3,halo:1e3,group:1e3,web:1e6,deep:1e9,cosmos:1e9}[f])}
}
function jump13(){
 custom13=null;let r=points[chosen];
 if(active===0){bodyPick13=r.name==='Earth'?'Moon':r.name;groupPick13='all';eventPick13=events13().findIndex(a=>a.body===bodyPick13)}
 else if(r.gc12)custom13={...r,family:'halo',pc:r.d*1000};
 else if(r.name.startsWith('COSMOS '))custom13=object13('cosmos',cos11().findIndex(a=>a.name===r.name));
 else custom13={...r,family:keys[active],idx:chosen,pc:r.d*[0,1,1000,1000,1e6,1e9][active]};
 openField(42)
}
function dataset13(){
 if(spaceCache13)return spaceCache13;
 let d=load('space13'),s=atob(d.v),n=s.length/6,c=new Float32Array(3*n),arr=[],start=0;
 const val=i=>(s.charCodeAt(i)+s.charCodeAt(i+1)*256)/65535;
 for(let [key,num] of Object.entries(d.families)){
  let k=arr.length;arr.push({key,start,num,color:['#bfe4ff','#6bddc8','#ffc590','#faa985','#acafff','#5ee7dc','#fff5c5','#ffda7d'][k]});
  for(let j=start;j<start+num;j++){
   let a=val(6*j)*2*pi,b=(val(6*j+2)-.5)*pi,r=.328+val(6*j+4)*.69;
   c[3*j]=r*cos(a)*cos(b);c[3*j+1]=r*sin(a)*cos(b);c[3*j+2]=r*sin(b)
  }
  start+=num
 }
 return spaceCache13={c,arr}
}
function distance13(v){return v>1e9?fmt(v/1e9,3)+' Gpc':v>1e6?fmt(v/1e6,2)+' Mpc':v>1e3?fmt(v/1e3,2)+' kpc':fmt(v,2)+' pc'}
function one13(){
 let db=ephem13(),ev=db.events;
 if(eventPick13<0)eventPick13=ev.findIndex(u=>u.body==='Jupiter');
 let e=ev[eventPick13],o=custom13||e;bodyPick13=e.body;
 let names=[...new Set(db.daily.map(x=>x.body))],family={field15:'Local volume',near:'Nearby stars',disc:'Milky Way',halo:'Halo clusters',group:'Local Group',web:'Galaxy survey',deep:'Deep sky',phangs:'PHANGS galaxies',cosmos:'COSMOS'};
 let day13=custom13?11:Math.round(e.day),atEvent=!custom13;
 let list=ev.map((p,i)=>[i,p]).filter(([i,p])=>p.body===bodyPick13&&(groupPick13==='all'||p.family===groupPick13));
 if(!list.some(a=>a[0]===eventPick13)){groupPick13='all';return one13()}
 let page=Math.floor(list.findIndex(a=>a[0]===eventPick13)/60),part=list.slice(page*60,page*60+60);
 tab(nav13()+`<div class=ey>107,983 directions · JPL DE440s</div><h2>One line of sight</h2>
 <div class=row><select id=near13 aria-label="Solar System body">${names.map(x=>opt(x,x)).join('')}</select><select id=family13 aria-label="Source catalog"><option value="all">All catalogs</option>${Object.entries(family).filter(([k])=>ev.some(p=>p.body===e.body&&p.family===k)).map(([k,v])=>opt(k,v)).join('')}</select></div>
 <div class=row style="margin-top:9px"><select id=visit13 aria-label="Sky passage" style="max-width:100%">${custom13?opt(-1,'Map selection · '+o.name):''}${part.map(([i,v])=>opt(i,v.name+' · '+fmt(v.sep_arcsec,1)+'″')).join('')}</select><button id=cycle13>Next</button>${list.length>60?'<button id=page13>More results</button>':''}</div>`+
 scopeCanvas('universe13',1100,915)+
 `<div class=row><button id=align13>Side view</button><button id=home13>Reset view</button><button id=in13>+</button><button id=out13>−</button><button id=event13>Closest approach</button></div>
 <input id=calendar13 type=range min=0 max=396 step=1 style="width:100%;margin-top:16px" aria-label="Days from December 1, 2026">
 <div class=line><small>Dec 2026</small><strong id=now13></strong><small>Jan 2028</small></div><p>Drag to rotate. Tap any visible point to explore it. Rings mark roughly 18 AU, 1 pc, 1 kpc, 1 Mpc, 1 Gpc and 10 Gpc in the equatorial plane. Distance grows logarithmically with a scale break at 1 pc. Planet sizes are enlarged. This is a sample of catalog positions. The empty regions include gaps in survey coverage.</p>`,
 `<div class=ey>${family[o.family]}</div><h2>${o.name}</h2>`+stat(o.origin?'Selected distance':o.neb?'Host distance':o.host?'Trial distance':o.pc>1e7&&o.family!=='phangs'?'Comoving distance':'Catalog distance',distance13(o.pc))+
 stat('RA / Dec',fmt(o.ra,4)+'° / '+fmt(o.dec,4)+'°')+(!custom13?stat('Selected body',e.body)+stat('Screen · UTC',e.utc.slice(0,19).replace('T',' '))+stat('Center separation',fmt(e.sep_arcsec,2)+'″')+stat('Sun angle',fmt(e.sun_deg,1)+'°')+stat('Foreground light time',fmt(e.au*499.00478,1)+' s'):'')+
 `<div id=extra13></div><div class=row style="margin:16px 0"><button id=open13>View source ↗</button><button id=local13>Solar System ↗</button></div><h3>Angular separation</h3>`+scopeCanvas('beam13',850,310)+
 `<p id=sep13></p><div class=row><button onclick="openField(43)">Jupiter &amp; quasar</button><button onclick="enter13('near',0)">Proxima</button><button onclick="enter13('phangs',0)">M74</button><button onclick="openField(51)">Local volume</button><button onclick="openField(55)">Light clock</button><button onclick="visit14()">SN 2026ahvu</button><button onclick="enter13('cosmos',128)">Roman field</button></div>
 <p>2,399 retained approaches come from a direction search across nine foreground bodies. The broad search uses system barycenters for Mars and the giant planets. A close passage alone cannot establish occultation, lensing or physical association. The Jupiter case has a separate check using its center.</p>`);
 let src=custom13||object13(o.family,o.idx);
 if(o.neb)html('extra13',stat('Hα · relative',fmt(o.speed,1)+' km/s')+'<p>All regions in this galaxy share one assumed distance. Gas velocity supplies no independent depth here.</p>');else if(src.time!=null)html('extra13',stat('Lookback time',fmt(src.time,3)+' Gyr')+stat('Redshift',fmt(src.z,5)));
 else if(o.pc<1e7)html('extra13',stat('Light travel',fmt(o.pc*3.26156,1)+' yr'));
 if(o.family==='near')$('extra13').insertAdjacentHTML('beforeend',stat('Annual parallax',fmt(1000/o.pc,2)+' mas')+stat('Proper motion',fmt(Math.hypot(src.pmRA,src.pmDec),1)+' mas/yr')+scopeCanvas('annual13',740,410)+'<p>Annual shift from Earth’s orbit with proper motion removed. The moving gold dot follows the calendar. East is left and north is up. The scale adjusts to each star.</p>');
 $('local13').onclick=()=>level(0,e.body==='Moon'?'Earth':e.body);
 $('open13').onclick=()=>{if(o.origin)return openField(o.origin);if(o.neb){gal14=o.which;id14=o.num;return openField(47)}if(o.family==='phangs')return openField(o.host?46:45);if(o.family==='halo')return haloHome(src.key);if(o.family==='cosmos')return openCos11(o.name);level(keys.indexOf(o.family),o.name)};
 let change=i=>{eventPick13=i;custom13=null;one13()};
 for(let [id,v] of [['near13',e.body],['family13',groupPick13],['visit13',custom13?-1:eventPick13]])$(id).value=v;
 $('near13').onchange=x=>{groupPick13='all';change(ev.findIndex(y=>y.body===x.target.value))};
 $('family13').onchange=x=>{groupPick13=x.target.value;change(ev.findIndex(y=>y.body===e.body&&(groupPick13==='all'||groupPick13===y.family)))};
 $('visit13').onchange=x=>{if(+x.target.value>=0)change(+x.target.value)};
 $('cycle13').onclick=()=>change(list[(list.findIndex(v=>v[0]===eventPick13)+1)%list.length][0]);
 if($('page13'))$('page13').onclick=()=>change(list[(page+1)*60>=list.length?0:(page+1)*60][0]);
 let {g,cv,line,say,dot}=tenPlot('universe13'),{arr,c}=dataset13(),picks=[],hold,raf=0;
 if(custom13)txt('event13','Return to passage');
 function draw(){
 if(!cv.isConnected)return;
 let az=spaceAngle13,t=spaceTilt13,S=410*spaceMag13,U=cos(az),V=sin(az),H=sin(t),T=cos(t);
 function xy(x,y,z){return [550+S*(x*U+y*V),452+S*((y*U-x*V)*H-z*T)]}
 function rd(a,b,r){return xy(r*cos(b*rad)*cos(a*rad),r*cos(b*rad)*sin(a*rad),r*sin(b*rad))}
 g.fillStyle='#030914';g.fillRect(0,0,1100,915);
 glow13(g,550,452,390,'#122b4a');
 for(let radius of [.16,.328,.516,.704,.893,.956]){
  g.beginPath();g.ellipse(550,452,radius*S,Math.max(1,Math.abs(radius*S*H)),0,0,2*pi);g.lineWidth=1.5;g.strokeStyle='#455e7e75';g.stroke()
 }
 picks=[];
 for(let a of arr){
  g.fillStyle=a.color;
  let step=Math.max(1,Math.ceil(a.num/(a.key==='web'||a.key==='deep'?2800:1500))),w=step>3?2.4:a.num<300?5:3.2;g.globalAlpha=a.num>300?.65:.91;
  for(let j=a.start;j<a.start+a.num;j+=step){
   let [x,y]=xy(c[3*j],c[3*j+1],c[3*j+2]);if(x<4||x>1096||y<5||y>900)continue;
   g.fillRect(x-w/2,y-w/2,w,w);picks.push([x,y,a.key,j-a.start])
  }
 }
 g.globalAlpha=1;
 let start=db.daily[names.indexOf(e.body)*397+day13],r=atEvent?{ra:e.body_ra,dec:e.body_dec,au:e.au}:start;
 let a=atEvent?e.source_ra:o.ra,b=atEvent?e.source_dec:o.dec;
 if(!atEvent&&o.family==='near'){
  let v=db.earth[day13],A=a*rad,B=b*rad,dt=2026.914+day13/365.25-(src.epoch||2000);
  a+=(dt*src.pmRA/1000-(-v[0]*sin(A)+v[1]*cos(A))/o.pc)/3600/cos(B);
  b+=(dt*src.pmDec/1000-(-sin(B)*(v[0]*cos(A)+v[1]*sin(A))+v[2]*cos(B))/o.pc)/3600
 }
 let [x,y]=rd(a,b,.328+.69*Math.log10(o.pc)/11),[u,v]=rd(r.ra,r.dec,.328+.0415*Math.log10(r.au/206264.806));
 line(550,452,x,y,'#8feddf',3);line(550,452,u,v,'#ffd498',5);
 for(let [xx,yy,col,label] of [[x,y,'#88f7df',o.name],[u,v,'#ffd297',e.body]]){
  glow13(g,xx,yy,40,col);crosshair13(g,xx,yy,13,col);dot(xx,yy,col,5);
  let l=clamp(xx+18,16,1080-label.length*16),d=clamp(yy-19,85,828);
  g.font='25px system-ui';g.lineWidth=6;g.strokeStyle='#040b18';g.strokeText(label,l,d);say(label,l,d,col,25)
 }
 dot(550,452,'#c3ebff',7);crosshair13(g,550,452,13,'#6c9ccc');
 say('Earth',490,500,'#b8c7df',24);
 if(o.family==='near'){
 let b0=tenPlot('annual13'),A=o.ra*rad,B=o.dec*rad,track=db.earth.map(([x,y,z])=>[370+164*(-x*sin(A)+y*cos(A)),205+164*(-sin(B)*(x*cos(A)+y*sin(A))+z*cos(B))]);
 b0.line(370,10,370,400);b0.line(86,205,655,205);for(let l=1;l<track.length;l++)b0.line(...track[l-1],...track[l],'#77dacc',3);
 for(let j=0;j<=360;j+=30)b0.dot(...track[j],'#a3d8f5',4);
 b0.dot(...track[day13],'#ffce83',10);b0.say('Scale bar',17,42,'#c0d5ea',24);b0.say(fmt(1000/o.pc,1)+' mas',17,75,'#9ce1da',23);b0.line(18,95,182,95,'#c0d5ea',2)
 }
 let angle=Math.acos(clamp(sin(b*rad)*sin(r.dec*rad)+cos(b*rad)*cos(r.dec*rad)*cos((a-r.ra)*rad),-1,1))/rad;
 let s=angle<1?fmt(angle*3600,2)+'″':fmt(angle,3)+'°';
 say('ICRS    /    LOG DISTANCE',24,41,'#95aeca',24);say('Δ   '+s,829,41,'#ffdc98',26);
 for(let [i,name] of ['Stars','Milky Way','Group','Survey','Deep sky'].entries()){dot(49+213*i,871,arr[i].color,6);say(name,67+213*i,880,arr[i].color,25)}
 let z=tenPlot('beam13');z.line(69,163,790,163);z.line(403,30,403,279,'#496076');
 let k=Math.min(180,Math.pow(10,Math.ceil(Math.log10(Math.max(angle*1.2,.00001))*3)/3));
 z.dot(403,160,'#76ead6',13);z.dot(403+344*angle/k,160,'#ffc785',8);
 z.say('Δ   '+s,38,56,'#e5f3fc',34);z.say('Scale   '+(k<1?fmt(k*3600,2)+'″':fmt(k,2)+'°'),504,56,'#b5c6de',26);
 z.say('Source',39,274,'#76ead6',28);z.say(e.body,565,274,'#ffc785',28);
 txt('sep13','Angular distance from the source, plotted on an adaptive scale. The 3D overview compresses depth. Close directions can overlap on screen.');
 txt('now13',atEvent?e.utc.slice(0,19).replace('T',' ')+' UTC':new Date(Date.UTC(2026,11,1+day13)).toISOString().slice(0,10));$('calendar13').value=day13
 }
 function queue13(){if(!raf)raf=requestAnimationFrame(()=>{raf=0;draw()})}
 $('calendar13').oninput=e=>{day13=+e.target.value;atEvent=false;queue13()};
 $('event13').onclick=()=>{if(custom13)return change(eventPick13);day13=Math.round(e.day);atEvent=true;draw()};
 $('align13').onclick=()=>{spaceAngle13=o.ra*rad;spaceTilt13=0;spaceMag13=1;draw()};
 $('home13').onclick=()=>{spaceAngle13=.61;spaceTilt13=.36;spaceMag13=1;draw()};
 $('in13').onclick=()=>{spaceMag13=Math.min(spaceMag13*1.4,5);draw()};$('out13').onclick=()=>{spaceMag13=Math.max(spaceMag13/1.4,.6);draw()};
 cv.style.touchAction='none';cv.onpointerdown=v=>{hold=[v.clientX,v.clientY,spaceAngle13,spaceTilt13];cv.setPointerCapture(v.pointerId)};
 cv.onpointermove=v=>{if(hold){spaceAngle13=hold[2]+.007*(v.clientX-hold[0]);spaceTilt13=clamp(hold[3]-.009*(v.clientY-hold[1]),-1.55,1.55);queue13()}};
 cv.onpointerup=v=>{if(hold&&Math.hypot(hold[0]-v.clientX,hold[1]-v.clientY)<6){let b=cv.getBoundingClientRect(),x=(v.clientX-b.left)*1100/b.width,y=(v.clientY-b.top)*915/b.height,m=25,p;for(let k of picks){let d=Math.hypot(k[0]-x,k[1]-y);if(d<m){m=d;p=k}}if(p)enter13(p[2],p[3])}hold=null};cv.onlostpointercapture=()=>hold=null;draw()
}
let whPeak=1,whLayer=0,whF=1,whMark=true;
function m7413(){
 let a=load('whorl13'),rows=rowObjects(a.rows).filter(o=>o.fwhm===whF),r=rows[whPeak-1],bands=['Composite','F770W','F1000W','F1130W','F2100W','F335M'].slice(0,a.images.length);
 let rel=rows.filter(o=>o.valid).map(o=>o.fold).sort((a,b)=>a-b),med=(rel[Math.floor((rel.length-1)/2)]+rel[Math.floor(rel.length/2)])/2;
 tab(nav13()+`<div class=ey>PHANGS–JWST / 9.84 Mpc</div><h2>Dust in the arms of M74</h2>
 <div class=row><select id=layer13 aria-label="Webb filter">${bands.map((s,i)=>opt(i,s)).join('')}</select><button id=mark13>${whMark?'Hide markers':'Show markers'}</button><button id=width13>Blur ${whF}″</button></div>`+
 scopeCanvas('whorlCv',900,970)+
 `<p>Tap a knot to inspect its surroundings. The composite assigns 7.7 μm to blue, 11.3 μm to green and 21 μm to red. Each layer uses its own stretch. Blank areas lack coverage. North is up and east is left.</p>
 <div class=row><button onclick="pickPeak14(whPeak)">Nearest gas ↗</button><button onclick="blur14=whF;openField(48)">Dust and gas ↗</button><button onclick="enter13('phangs',0)">Place in One sky ↗</button><button onclick="level(3,'Andromeda')">Local Group ↗</button><button onclick="openField(8)">Galaxy rotation ↗</button></div>
 <p>Images from PHANGS–JWST, NASA, ESA, CSA and STScI. <a href="https://doi.org/10.17909/ew88-jt15" target="_blank" rel="noopener">Release and credits ↗</a></p>`,
 `<div class=ey>F1000W peaks / 144 locations</div><h2>Region ${r.peak}</h2><div class=row><select id=peak13 aria-label="Peak number">${rows.map(o=>opt(o.peak,'Region '+o.peak)).join('')}</select><button id=whNext>Next</button></div>`+
 scopeCanvas('whCut',720,345)+stat('RA / Dec',fmt(r.ra,5)+'° / '+fmt(r.dec,5)+'°')+stat('Projected radius',fmt(r.projected_pc/1000,2)+' kpc')+
 stat('Center ratio',r.valid?fmt(r.inR,3):'Below cut')+stat('Surrounding ratio',r.valid?fmt(r.outR,3):'Below cut')+
 stat('Center ÷ surroundings',r.valid?fmt(r.fold,3)+'×':'—')+
 '<p>We add the 7.7 and 11.3 μm signals and divide by 21 μm. The smaller circle is about 31 pc in radius. The comparison annulus spans 67–105 pc.</p>'+
 scopeCanvas('whSummary',780,326)+
 stat('Lower at the center',rel.filter(x=>x<1).length+' / '+rel.length)+stat('Median center ÷ annulus',fmt(med,3)+'×')+
 '<p>These bands are sensitive to aromatic carbon compounds and warm dust. A lower ratio could reflect stronger continuum heating, different grain populations or both. This measurement alone cannot determine abundances.</p>'+
 '<details><summary>Band means and selection</summary>'+bands.slice(1).map(k=>stat(k+' · center / ring',r['in'+k.toLowerCase()]==null?'No coverage':fmt(r['in'+k.toLowerCase()],2)+' / '+fmt(r['out'+k.toLowerCase()],2))).join('')+
 '<p>Means in MJy/sr. Local maxima were selected at 10 μm, independently of the ratio bands, with 5″ separation. The blur toggle changes the approximate common resolution used for the numerical readings. Display images stay at their original resolution. F335M includes continuum.</p></details>');
 $('layer13').value=whLayer;$('peak13').value=whPeak;$('layer13').onchange=x=>{whLayer=+x.target.value;m7413()};$('peak13').onchange=x=>{whPeak=+x.target.value;m7413()};
 $('mark13').onclick=()=>{whMark=!whMark;m7413()};$('width13').onclick=()=>{whF=whF===1?1.4:1;m7413()};$('whNext').onclick=()=>{whPeak=whPeak%rows.length+1;m7413()};
 let p=tenPlot('whorlCv'),im=new Image(),w=900,h=w*1040/756,k=w/a.width,off=(970-h)/2;
 const pos=o=>[(o.x+.5)*k,off+h-(o.y+.5)*h/a.height];
 im.onload=()=>{
  if(!p.cv.isConnected)return;
  p.g.drawImage(im,0,off,w,h);
  if(whMark)for(let o of rows){let [x,y]=pos(o);crosshair13(p.g,x,y,7,o.fold<1?'#9fe9e69a':'#ffca799c')}
  let [x,y]=pos(r);crosshair13(p.g,x,y,22,'#ffdb8a');p.line(x+22,y,x+57,y,'#ffdb8a',3);
  p.g.fillStyle='#040b18c9';p.g.fillRect(0,0,230,62);p.say(bands[whLayer],22,41,'#e1faff',27);
  p.line(26,923,26+1000/(9.84e6/206264.806)/a.pix*k,923,'#fff',4);p.say('1 kpc',26,900,'#fff',25);
  let b=tenPlot('whCut'),u=(r.x+.5)*756/a.width,v=1040-(r.y+.5)*1040/a.height;
  for(let i=0;i<2;i++){let z=i?19:65,X=20+i*365;b.g.drawImage(im,u-z,v-z,2*z,2*z,X,14,316,316);
   if(i)for(let radius of [.65,1.4,2.2])crosshair13(b.g,X+158,172,158*radius*.4/(z*a.pix),radius===.65?'#ffdb8a':'#a0f7ec')
   else crosshair13(b.g,X+158,172,18,'#ffd183')
  }
 };im.src=a.images[whLayer];
 p.cv.onclick=e=>{let b=p.cv.getBoundingClientRect(),x=900*(e.clientX-b.left)/b.width,y=970*(e.clientY-b.top)/b.height,best=42,id;for(let o of rows){let [xx,yy]=pos(o),d=Math.hypot(x-xx,y-yy);if(d<best){best=d;id=o.peak}}if(id){whPeak=id;m7413()}};
 let b=tenPlot('whSummary'),X=v=>clamp(391+145*Math.log2(v),32,747);
 b.line(391,20,391,240,'#ffd286',2);b.say('Equal',405,41,'#ffd286',22);
 for(let o of rows)if(o.valid)b.dot(X(o.fold),60+o.peak*61%165,o.fold<1?'#7cd7cf':'#e9ad7f',5);
 if(r.valid)crosshair13(b.g,X(r.fold),60+r.peak*61%165,11,'#fff');
 for(let i of [.25,.5,1,2,4])b.say(i+'×',X(i)-17,287,'#bdccde',25)
}
