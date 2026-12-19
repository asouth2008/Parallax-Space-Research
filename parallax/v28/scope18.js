let horizonCache18,ringCache18,pixelCache18,log18=17.62,target18='Sagittarius B2',focus18=false,channel18=0,segment18=12,inc18=0,filter18='i',quarter18=0,sub18=true;
const colors18=['#ffcc86','#6dddd0','#96b9ff','#fff1b7','#ff976b','#b5a3ff','#f798cc'],zones18=['Solar System','Nearby stars','Milky Way','Local Group','Nearby galaxies','Galaxy survey','Deep sky'];
function interval18(s){
 let [unit,f]=s<120?['seconds',1]:s<7200?['minutes',60]:s<172800?['hours',3600]:s<31557600?['days',86400]:s<31557600e6?['years',31557600]:s<31557600e9?['million years',31557600e6]:['billion years',31557600e9];return fmt(s/f,2)+' '+unit
}
function jump18(s){focus18=false;target18=s;log18=17.62;openField(64)}
function horizon18(){
 if(!horizonCache18){
  let d=load('depth18'),a=rowObjects(d.rows).concat(add20(),add21(),add22(),data23().sky.concat(data24().sky,data25().sky,data26().sky,data27().sky,data28().sky).map(r=>({...r,lp:Math.log10(r.pc),lt:Math.log10(r.seconds)}))).concat([{"name": "Sgr A* field", "zone": 2.0, "ra": 266.416837, "dec": -29.00781, "source": "field", "idx": 5.0, "l": 359.9442577469125, "b": -0.04616743241689634, "lt": 11.93040279726378, "lp": 3.917872955198848}, {"name": "Sagittarius B2", "zone": 2.0, "ra": 266.84, "dec": -28.38, "source": "field", "idx": 6.0, "l": 0.6735389317465127, "b": -0.0372571529623256, "lt": 11.915619829056874, "lp": 3.9030899869919438}]).sort((a,b)=>a.lt-b.lt);
  for(let r of a){let t=r.l*rad,p=r.b*rad;r.xyz=[cos(p)*cos(t),cos(p)*sin(t),sin(p)];r.key=r.source==='path28'||(r.source==='field23'||r.source==='field24'||r.source==='field25'||r.source==='field26'||r.source==='field27')||r.source==='field'||r.source==='tour'||[20000001,20134340,20136199].includes(r.idx)}
  horizonCache18={a,h:rowObjects(d.anchors)}
 }
 let {a,h}=horizonCache18,sel=a.find(r=>r.name===target18)||a[0],points18=[],redraw;
 tab(menu16()+`<div class=ey>Earth · 12 December 2026 · 00 UTC</div><h2>How far back can we see?</h2>
 <div class=row>${['One hour','One day','30 years','Milky Way','Group','All'].map((s,i)=>`<button data-age="${i}">${s}</button>`).join('')}</div>
 ${scopeCanvas('reach18',914,854)}
 <div id=limit18></div><input id=age18 aria-label="Maximum light travel time" value="${log18}" type=range min=.14 max=17.62 step=.01 style="width:100%">
 <div class=row><button id=focus18>${focus18?'Show all layers':'Isolate outer layer'}</button><small>Drag to orbit · tap to inspect</small></div>
 <p>${zones18.map((v,i)=>tag17(colors18[i],v)).join(' ')}</p>`,
 `<div class=ey>Shared catalog · light travel</div><h2 id=target18></h2>
 <input id=seek18 autocomplete=off placeholder="Find Ceres, a star or a galaxy" aria-label="Search mapped objects" style="width:100%"><div class=row id=hits18></div>
 <div class=row id=goals18></div><div class=row><button onclick="openField(71)">Follow B 452 ↗</button><button onclick="openField(73)">M31 motion ↗</button></div><div class=row><button onclick="openField(77)">B 452 close-up ↗</button><button onclick="openField(80)">Test both motions ↗</button></div><div class=row><button onclick="inspect22=68;study(84)">Inspect Brick 68 ↗</button><button onclick="study(87)">Align LIGO signals ↗</button></div><div id=details18></div>
 <div class=row><button id=visit18 class=on>Explore object ↗</button><button onclick="openField(60)">Guided route ↗</button></div>
 <h3>Reading this view</h3><p>Radius shows the logarithm of light travel time. Each ring is a power of ten in seconds in the Galactic plane. The outer layer spans the latest factor of 100 in time below the limit. The selected object can be behind the plane.</p>
 <p>The slider filters the light we receive at Earth by how long it traveled. It does not rewind the objects. Distant systems appear as they were when their light left. Their comoving distances account for cosmic expansion.</p>
 <p>Names come from overlapping surveys. Each point is a catalog entry. This sample includes every small body in the atlas and a subset of the stellar and galaxy catalogs.</p>`);
 function choose18(r){
  sel=r;target18=r.name;
  if(r.lt>log18||focus18&&r.lt<log18-2)log18=Math.min(17.62,Math.ceil((r.lt+.09)*100)/100);
  $('age18').value=log18;info();redraw()
 }
 function offer(id,items){let el=$(id);el.replaceChildren();for(let r of items){let b=document.createElement('button');b.textContent=r.name.length>26?r.name.slice(0,25)+'…':r.name;b.onclick=()=>choose18(r);el.append(b)}}
 $('seek18').oninput=e=>{let s=e.target.value.toLowerCase().trim();offer('hits18',s?a.filter(r=>r.name.toLowerCase().includes(s)).slice(0,6):[])};
 offer('goals18',['TN J0121+1320','ATO J026.6489+49.2452','Pablo’s Galaxy','Pegasus W','Skyfire 12630','Skyfire 19346','Skyfire 533583','NGC 5195','Antennae midpoint','R136 field','J0146+4914','M74 parallel','MZS-1','J0100+2802','Voyager 1','SN 1987A · ring','FRB20220610A','3I / ATLAS','The Brick','J1024-0719','Moon','1 Ceres (A801 AA)','Jupiter','Proxima Centauri','Kepler-66','Orion Bar','Sgr A* field','Sagittarius B2','Arches core','Quintuplet field','Andromeda','DES 1339609','NGC 1317','Quasar J114356'].map(v=>a.find(r=>r.name===v)).filter(Boolean));
 function info(){
  let r=sel,p=10**r.lp,hz=h.find(v=>v.spkid===r.idx),seconds=10**r.lt;
  txt('target18',r.name);
  html('details18',stat('Layer',zones18[r.zone])+stat('Light travel',interval18(seconds))+stat(r.zone===6?'Comoving distance':r.zone===5?'Redshift distance':'Distance',r.zone===0?fmt(p*206264.806,5)+' AU':p<1000?fmt(p,2)+' pc':p<1e6?fmt(p/1e3,2)+' kpc':fmt(p/1e6,3)+' Mpc')+stat('RA / Dec',fmt(r.ra,4)+'° / '+fmt(r.dec,4)+'°')+
  (r.zone===0?stat('Emission · UTC',new Date(Date.UTC(2026,11,12)-seconds*1000).toISOString().slice(5,19).replace('T',' ')):'')+
  (r.source==='rock'?(hz?stat('Orbit model vs Horizons',fmt(hz.offset_as,2)+'″')+'<p>JPL Horizons supplies the position here. The Solar System view uses approximate orbital elements.</p>':'<p>Light-time adjusted two-body estimate. Small-body orbits omit planetary perturbations. Use Horizons for pointing.</p>'):''))
 }
 $('visit18').onclick=()=>{
  let r=sel;
  if(r.source==='path28')return nav28(r.idx===1?1:2);
  if(r.source==='field26'||r.source==='field27')return openField(r.idx);
  if(r.source==='field25'){
    if(r.idx===106)pick25[4]=data25().lines.findIndex(v=>'Skyfire '+v.key===r.name);
    return openField(r.idx)
  }
  if((r.source==='field23'||r.source==='field24'))return openField(r.idx);
  if(r.source==='rock'){day='2026-12-12';return seeRock(r.idx)}
  if(r.source==='probe'){probe22=r.idx;date22=345;return openField(82)}if(r.source==='shock')return openField(85);if(r.source==='burst'){fr22=true;burst22=r.idx;return openField(86)}if(r.source==='visitor'){which21=r.idx;zoom21=1;at21=null;return openField(76)}if(r.source==='brick')return openField(78);if(r.source==='pulsar'){pulse21=r.idx;return openField(79)}if(r.source==='des'){sn20=r.idx;return openField(75)}if(r.source==='field'){if(r.idx>6){area20=r.idx===7?'arches':'pistol';idx20=1;star20='';return openField(72)}if(r.idx<2)host17=r.idx;return openField([66,66,61,65,59,69,67][r.idx])}
  if(r.source==='tour'){route16=r.idx;return openField(60)}
  if(r.source==='volume')return volGo15(r.idx);
  if(r.source==='cosmos_depth')return enter13('cosmos',r.idx);
  level(r.zone<=3?r.zone:r.zone-1,r.name)
 };
 function allowed(r){return r.lt<=log18&&(!focus18||r.lt>=log18-2)}
 function change(v){log18=v;$('age18').value=v;if(!allowed(sel)){let r=a.filter(allowed).at(-1);if(r){sel=r;target18=r.name;info()}}redraw()}
 $('age18').oninput=e=>change(+e.target.value);
 $('lhs').querySelectorAll('[data-age]').forEach(b=>b.onclick=()=>change([Math.log10(3600),Math.log10(86400),Math.log10(30*31557600),12.7,14.15,17.62][+b.dataset.age]));
 $('focus18').onclick=()=>{focus18=!focus18;txt('focus18',focus18?'Show all layers':'Isolate outer layer');change(log18)};
 info();
 let cv=$('reach18');
 redraw=orbitDrag16(cv,proj=>{
  let {g,line,dot,say}=tenPlot(cv.id),X=457,Y=425;
  let r0=focus18?Math.max(0,log18-2):0,F=t=>18+372*(t-r0)/(log18-r0);
  let glow=g.createRadialGradient(X,Y,0,X,Y,442);glow.addColorStop(0,'#103354');glow.addColorStop(.58,'#08182d');glow.addColorStop(1,'#040b18');dot(X,Y,glow,442);
  for(let j=Math.ceil(r0);j<=log18;j++){
   g.beginPath();for(let m=0;m<=128;m++){let t=m*pi/64,[x,y]=proj([cos(t),sin(t),0]);g.lineTo(X+x*F(j),Y-y*F(j))}g.lineWidth=1.6;g.strokeStyle=j%3?'#8dbad222':'#89b6cf55';g.stroke()
  }
  let hits=[],marks=[];points18=[];
  for(let r of a){
   if(!allowed(r))continue;
   let [x,y,z]=proj(r.xyz),f=F(r.lt),u=X+x*f,v=Y-y*f,c=colors18[r.zone];
   points18.push([u,v,r]);if(r.key)marks.push([u,v,r]);
   g.fillStyle=c+(z>0?'c7':'76');let w=r.zone===0?1.9:2.8;g.fillRect(u,v,w,w)
  }
  dot(X,Y,'#e4faff',5);
  for(let [x,y,r] of marks.sort((a,b)=>+(b[2]===sel)-+(a[2]===sel))){
   let color=colors18[r.zone];dot(x,y,color+'38',10);dot(x,y,color,4.3);
   if(r===sel)continue;
   if(hits.some(([u,v])=>Math.abs(x-u)<171&&Math.abs(y-v)<31)||Math.hypot(x-X,y-Y)<37)continue;
   if(r.name.length<=18&&hits.length<10){let w=x>695?x-15-r.name.length*11:x+11;g.lineWidth=5;g.strokeStyle='#060e21';g.font='20px system-ui';g.strokeText(r.name,w,y-6);say(r.name,w,y-6,color,20);hits.push([x,y])}
  }
  let k=points18.find(v=>v[2]===sel);
  if(k){let [x,y]=k;g.setLineDash([4,6]);line(X,Y,x,y,'#ffffffbb',2);g.setLineDash([]);g.strokeStyle='#fff';g.beginPath();g.arc(x,y,14,0,2*pi);g.lineWidth=2.5;g.stroke();say(sel.name.slice(0,36),26,821,'#fff',24)}
  else say('No entries in this time interval',26,818);
  say('EARTH',X-29,Y+26,'#b3daf5',17);say(interval18(10**log18),24,38,'#d3ecff',24);
  txt('limit18',interval18(10**log18)+'   ·   '+fmt(points18.length,0)+' entries')
 },(x,y)=>{let best=21,r;for(let [u,v,q] of points18){let d=Math.hypot(u-x,v-y)*(q.key?.5:1);if(d<best){best=d;r=q}}if(r)choose18(r)})
 if(!allowed(sel))change(log18)
}
function ring18(){
 if(!ringCache18){let d=load('ring18');ringCache18={img:d.img,c:rowObjects(d.cells),v:rowObjects(d.vel),a:rowObjects(d.rot),s:rowObjects(d.lines)}}
 let {img,c,v,a,s}=ringCache18,sets=['Webb','Roman','Velocity','CO gas','7.7 μm'],ii=[23.2,15.7,30.7][inc18];
 let model=v.filter(r=>Math.abs(r.inc-ii)<.01&&r.sectors===24),m=model.find(r=>r.radius===11),col=z=>z>0?'#ff9181':'#66d4ff';
 tab(menu16()+`<div class=ey>Fornax A group · NGC 1317 · 19.11 Mpc</div><h2>Inside a rotating ring</h2>
 <div class=row>${sets.map((n,i)=>button14(n,'channel18='+i+';ring18()',channel18===i)).join('')}</div>
 ${scopeCanvas('disk18',810,810)}
 <div id=sector18></div><input id=az18 type=range aria-label="Ring sector" min=0 max=23 step=1 value="${segment18}" style="width:100%">
 <p>Tap around the ring or move the slider. North is up, east left. Each wedge covers 15° in the disk model. The outlined annulus spans 10–12″ in deprojected radius.</p>
 <p>${['Webb NIRCam F150W in blue, MIRI F770W in green and F2100W in red. Each has its own contrast.','Roman WFI F062, F158 and F213. Two detectors per filter. Dark flecks include masked pixels.','ALMA CO velocity. Blue approaches relative to the galaxy center, red recedes. Dark regions lack a measurement.','ALMA integrated CO(2–1) brightness traces molecular gas.','Webb MIRI F770W includes aromatic emission and continuum.'][channel18]}</p>
 <div class=row><button onclick="jump18('NGC 1317')">Light horizons ↗</button><button onclick="skymark15('NGC 1317',50.684542,-37.103694,19.11,65)">One sky ↗</button><button onclick="openField(3)">Fornax field ↗</button></div>`,
 `<div class=ey>ALMA · molecular gas</div><h2>Which side is receding?</h2>
 ${scopeCanvas('line18',740,304)}<div id=read18></div>
 <p>Mean spectra from opposite sectors. The dashed line is the systemic velocity. The spectral shift measures line-of-sight motion. Tracking rotation over the two years between images would require resolving only about 0.004 milliarcseconds.</p>
 <h3>Reconstruct the disk</h3><div class=row>${[23.2,15.7,30.7].map((n,i)=>button14(n+'°','inc18='+i+';ring18()',i===inc18)).join('')}</div>
 ${scopeCanvas('rings18',740,460)}
 ${stat('Deprojected ring radius',fmt(m.pc,0)+' pc')+stat('Circular speed model',fmt(m.velocity,1)+' km/s')+stat('One orbit',fmt(m.period_myr,1)+' million years')+stat('Spherical mass equivalent',fmt(m.equiv_msun/1e9,2)+' billion Suns')}
 <p>Drag the disk to rotate. Dots sample gas brightness. Color shows measured motion. Inclination changes the speed fit. The sky overlay and spectra stay at the reference geometry. The spherical estimate includes all gravitating matter and cannot isolate dark matter.</p>
 <h3>How well do the patches align?</h3><div id=rho18></div>
 <p>Mean rank correlation with CO brightness around four rings. All four series match best at the observed orientation among 24 tested rotations. This measures association. The gas and infrared structures differ within the ring.</p>`);
 html('rho18',[['dust','Webb · 7.7 μm'],['warm','Webb · 21 μm'],['color2','Roman · color, WFI02'],['color5','Roman · color, WFI05']].map(([k,n])=>stat(n,fmt(a.find(r=>r.radius===0&&r.shift===0&&r.band===k).rho,3))).join(''));
 let im=new Image(),cv=$('disk18'),g=cv.getContext('2d'),P=221.5*rad,xy=(t,r)=>{let u=cos(t)*r,w=sin(t)*r*cos(23.2*rad);return [405-(u*sin(P)+w*cos(P))*11.25,405-(u*cos(P)-w*sin(P))*11.25]};
 function outline(j,r,c0,width){
  let t0=j===null?0:(j-12)*pi/12;g.beginPath();for(let k=0;k<=144;k++)g.lineTo(...xy(t0+k/144*(j===null?2*pi:pi/12),r));g.strokeStyle=c0;g.lineWidth=width;g.stroke()
 }
 function draw(){
  if(!cv.isConnected||!im.naturalWidth)return;
  g.drawImage(im,0,0,810,810);for(let j of [10,12]){outline(null,j,'#051328aa',4);outline(null,j,'#e7feffcb',1.7)}
  for(let k of [segment18,(segment18+12)%24]){let color=k===segment18?'#ffe198':'#86ecfc';outline(k,11,color,14);let [x,y]=xy((k-11.5)*pi/12,15);g.fillStyle='#07172a';g.beginPath();g.arc(x,y,17,0,2*pi);g.fill();g.fillStyle=color;g.font='bold 22px system-ui';g.fillText(k===segment18?'A':'B',x-8,y+8)}
  g.fillStyle='#fff';g.fillRect(32,765,121.43,4);g.font='22px system-ui';g.fillText('1 kpc',33,751);
  let {line,dot,say,g:h}=tenPlot('line18'),X=x=>390+(x-1930.53)*2.75;
  let val=s.filter(r=>Math.abs(r.kms-1930.53)<110);
  let A='s'+segment18,B='s'+((segment18+12)%24),top=Math.max(...val.flatMap(v=>[v[A],v[B]])),Y=y=>231-y*174/top;
  h.setLineDash([5,5]);line(390,18,390,235,'#91aabd');h.setLineDash([]);line(66,231,710,231);
  for(let z of [-100,-50,0,50,100])say(z+'',X(1930.53+z)-17,265);
  say('Offset from 1,930.5 km/s',256,296,'#daeaff',19);say(fmt(top,2)+' K',15,41);
  for(let [k,cl] of [[A,'#ffe198'],[B,'#86ecfc']])val.forEach((v,i)=>{if(i)line(X(val[i-1].kms),Y(val[i-1][k]),X(v.kms),Y(v[k]),cl,3)});
  let r=c.find(v=>v.radius===11&&v.sector===segment18),p=c.find(v=>v.radius===11&&v.sector===(segment18+12)%24);
  txt('sector18','Sector '+(segment18+1)+' / 24   ·   angle '+r.theta+'° from the receding axis');
  html('read18',stat('A · median offset',fmt(r.speed,1)+' km/s')+stat('B · median offset',fmt(p.speed,1)+' km/s')+stat('A · integrated CO',fmt(r.gas,2)+' K km/s')+stat('A · Webb F770W',fmt(r.dust,2)+' MJy/sr'))
 }
 let redraw=orbitDrag16($('rings18'),proj=>{
  let {line,dot,say,g}=tenPlot('rings18'),loc=(r,t)=>{let [x,y,z]=proj([r*cos(t),r*sin(t),0]);return [370+x*12,227-y*12,z]};
  for(let r of [5,9,11,13,17]){
   let v=loc(r,0);for(let j=1;j<=96;j++){let w=loc(r,j*pi/48);line(v[0],v[1],w[0],w[1],r===11?'#fff3bdaa':'#355069',r===11?3:1.6);v=w}
  }
  let q=c.filter(k=>k.radius<=17).map(k=>[...loc(k.radius,k.theta*rad),k]).sort((a,b)=>a[2]-b[2]);
  for(let [x,y,z,k] of q){let r=clamp(Math.sqrt(k.gas||0)*1.45,1.8,11);dot(x,y,col(k.speed)+'30',r+3);dot(x,y,col(k.speed),r);if(k.radius===11&&k.sector===segment18){g.strokeStyle='#ffe198';g.lineWidth=3;g.beginPath();g.arc(x,y,r+6,0,2*pi);g.stroke()}}
  say('Approaching',19,36,'#66d4ff');say('Receding',605,36,'#ff9181')
 });
 im.onload=draw;im.src=img[channel18];
 $('az18').oninput=e=>{segment18=+e.target.value;draw();redraw()};
 cv.onclick=e=>{let b=cv.getBoundingClientRect(),x=(e.clientX-b.left)*810/b.width-405,y=(e.clientY-b.top)*810/b.height-405,t=Math.atan2((-x*cos(P)+y*sin(P))/cos(23.2*rad),-x*sin(P)-y*cos(P));$('az18').value=Math.floor(12*t/pi+12)%24;$('az18').dispatchEvent(new Event('input'))}
}
function pixels18(){
 if(!pixelCache18){let p=load('hosts18');pixelCache18={...p,trial:rowObjects(p.trial),angles:rowObjects(p.angles),tests:rowObjects(p.tests),summary:rowObjects(p.summary)}}
 let d=pixelCache18,n=host17+66,host='Kepler-'+n,f=filter18,keep=r=>r.host===host,band=r=>keep(r)&&r.band===f,tests=d.tests.filter(v=>keep(v)&&!v.phase),sum=d.summary.filter(keep),main=sum.find(v=>!v.phase),q=tests[quarter18]||tests[0],u=d.images['k'+n+'_'+q.quarter],a=d.angles.filter(band),z=d.trial.filter(band),off=n===66?[.86,2.55]:[-3.214,-1.515];
 tab(menu16()+`<div class=ey>Pan-STARRS · historical stacks</div><h2>Was the neighbor already there?</h2>
 <div class=row>${[66,67].map((k,i)=>button14('Kepler-'+k,'host17='+i+';quarter18=0;pixels18()',host17===i)).join('')}</div>
 <div class=row>${[...'grizy'].map(k=>button14(k,"filter18='"+k+"';pixels18()",k===f)).join('')}${button14(sub18?'Original stack':'Subtract mirror','sub18=!sub18;pixels18()')}</div>
 ${scopeCanvas('older18',690,690)}
 <p>North up · east left · 16″ across. Gold marks the predicted neighbor direction. ${sub18?'White marks excess light after subtracting a 180° rotation. The dark counterpart is introduced by subtraction.':'The image has been centered on the bright star and stretched for display.'}</p>
 ${stat('Target rank among 36 angles',a[0].rank+' / 36')+stat('First place across settings',z.filter(v=>v.rank===1).length+' / 9')}
 <p>${n===66?'The Roman position ranks first in r, i, z and y. In g it ranks fourth. A pre-existing source is plausible. The crowded background and the bright star’s wings complicate the measurement.':'Gaia projects the southwest neighbor back to the earlier observing period. It ranks first in all five stacks. This serves as a comparison for the fainter source beside Kepler-66.'} The angles and settings overlap. They are not independent trials.</p>
 <div class=row><button onclick="openField(63)">Roman field ↗</button><button onclick="jump18('${host}')">Light horizons ↗</button></div>`,
 `<div class=ey>Kepler · difference images</div><h2>Where did the light drop?</h2>
 <select id=q18 style="width:100%" aria-label="Kepler quarter">${tests.map((k,i)=>opt(i,'Quarter '+k.quarter+' · '+k.events+' transits')).join('')}</select>
 ${scopeCanvas('signal18',760,415)}
 <p>${tag17('#ffe390','Host')+tag17('#8be8ff','Neighbor')} Detector orientation changes with the spacecraft. The left image shows baseline light. Gold on the right indicates a drop in light. Blue indicates a rise. Each panel is scaled separately.</p>
 ${scopeCanvas('quarters18',760,306)}
 <p>The host template scores higher in ${main.wins} of ${main.quarters} quarters. The selected quarter is highlighted. The comparison shifts a copy of the local light pattern to the neighbor’s position.</p>
 ${stat('Transit windows',main.events)+stat('Mean score difference',fmt(main.contrast,1))+stat('95% quarter bootstrap',fmt(main.lo,1)+' to '+fmt(main.hi,1))+stat('−¼ orbit control',fmt(sum[1].contrast,1))+stat('+¼ orbit control',fmt(sum[2].contrast,1))}
 <p>Scores are normalized template projections multiplied by a million. They are distinct from transit depth. Crowd light, pixel sampling and pointing can bias the template.${host17?' The negative-phase control also favors the host weakly, so small offsets need caution.':''} See Cluster planets for the flux curves.</p>`);
 let im=new Image(),cv=$('older18');
 im.onload=()=>{if(!cv.isConnected)return;let {g,say}=tenPlot(cv.id);g.drawImage(im,0,0,690,690);g.strokeStyle='#efefef88';g.lineWidth=1.5;
  for(let v of a){let t=v.rotation*rad,x=345-(off[0]*cos(t)-off[1]*sin(t))*690/16.1,y=345-(off[0]*sin(t)+off[1]*cos(t))*690/16.1;
   g.beginPath();g.arc(x,y,v.rotation?3:23.6,0,pi*2);g.strokeStyle=v.rotation?'#c3e8ff99':'#ffcc5a';g.lineWidth=v.rotation?1.5:4;g.stroke()}
  g.fillStyle='#040917cf';g.fillRect(18,16,251,46);say('PS1  /  '+f+'   ·   '+(sub18?'Residual':'Stack'),33,48,'#fff',24)
 };im.src=d.photos[n+f][+sub18];
 $('q18').value=quarter18;$('q18').onchange=e=>{quarter18=+e.target.value;pixels18()};
 let {g,line,dot,say}=tenPlot('signal18');
 for(let j of [0,1]){
  let data=j?u.d:u.b,w=data[0].length,h=data.length,z=318/Math.max(h,w),X=193+j*378-z*w/2,Y=222-z*h/2,M=Math.max(...data.flat().map(Math.abs));
  say(j?'Light lost':'Before transit',X,36,'#dceaff',24);
  data.forEach((row,y)=>row.forEach((v,x)=>{let t=Math.sqrt(Math.abs(v)/M);g.fillStyle=v<0?'rgba(91,185,255,'+t+')':'rgba(255,199,112,'+t+')';g.fillRect(X+x*z,Y+(h-y-1)*z,z-2,z-2);if(!u.mask[y][x]){g.fillStyle='#02071c77';g.fillRect(X+x*z,Y+(h-y-1)*z,z-2,z-2)}}));
  for(let l of [0,1]){g.strokeStyle=l?'#87f4ff':'#fff3a0';g.lineWidth=3;g.beginPath();g.arc(X+(u.x+.5+l*u.dx)*z,Y+(h-u.y-.5-l*u.dy)*z,10,0,2*pi);g.stroke()}
 }
 let p=tenPlot('quarters18'),max=Math.max(...tests.flatMap(x=>[x.host_projection,x.neighbor_projection])),Y=x=>239-x*175/max;
 p.line(25,239,735,239);p.say('Host vs neighbor score',25,35);
 tests.forEach((r,i)=>{let x=48+i*667/(tests.length-1);if(i===quarter18){p.g.fillStyle='#33567c77';p.g.fillRect(x-17,48,34,200)}
  p.line(x,Y(r.host_projection),x,Y(r.neighbor_projection),'#9da8b7',3);p.dot(x,Y(r.host_projection),'#ffe390',7);p.dot(x,Y(r.neighbor_projection),'#8be8ff',6);p.say(''+r.quarter,x-10,274,'#bdcfe0',18)})
}
