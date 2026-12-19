let which21=2,at21=null,zoom21=1,method21='plane',target21=22,filter21='mix',pulse21=27,sat21=0,dist21=761,side21=1,ruler21=1;
const take21=k=>cache19[k+'21']??=load(k+'21'),rows21=k=>rowObjects(take21(k)),go21=(i,s)=>button14(s+' ↗','openField('+i+')',false);
const add21=()=>rows21('sky').map(r=>({...r,lp:Math.log10(r.pc),lt:Math.log10(r.seconds)}));
const pos21=(x,n=1)=>(x>0?'+':'')+fmt(x,n),css21='style="width:100%"';
function beam21(g,x,y,c,r){
 let a=g.createRadialGradient(x,y,0,x,y,r*6);a.addColorStop(0,c);a.addColorStop(.18,c+'75');a.addColorStop(1,c+'00');
 g.fillStyle=a;g.fillRect(x-r*6,y-r*6,r*12,r*12);g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,2*pi);g.fill()
}
function pick21(a,x,y){
 let d=a.map(p=>Math.hypot(p[0]-x,p[1]-y)),i=d.indexOf(Math.min(...d));return d[i]<32?i:-1
}
function visitors21(){
 let d=take21('visitor'),w=d.paths[which21],e=rowObjects(d.events).slice(6*which21,6*which21+6),q=e[0],names=e.map(k=>k.body),cols=['#f9b85e','#a6a7b5','#f4ca94','#86c7ff','#fd9178','#ebbc89'],n=w.p[0].length;
 const time=k=>new Date((k-2440587.5)*86400000).toISOString().slice(0,10);
 if(at21==null)at21=q.jd;
 tab(menu16()+`<div class=ey>JPL Horizons · Solar System</div><h2>Three paths through the Sun’s gravity</h2>
 <div class=row>${d.paths.map((r,i)=>button14(r.name,'which21='+i+';at21=null;zoom21=1;study(76)',i===which21)).join('')}</div>
 ${scopeCanvas('vis21',900,780)}<div id=viswhen21></div>
 <input type=range id=vtime21 min="${w.start}" max="${w.start+2*(n-1)}" step=".01" value="${at21}" ${css21} aria-label="Orbit date">
 <div class=row>${[0,3,4,5].map(i=>button14('Closest to '+names[i],'at21='+e[i].jd+';zoom21='+(i===5?(which21===2?2:0):1)+';study(76)',Math.abs(at21-e[i].jd)<.1)).join('')}</div>
 <div class=row>${[0,1,2].map((v,i)=>button14(['Whole passage','Inner planets','Jupiter'][i],'zoom21='+v+';study(76)',i===zoom21)).join('')}</div>
 <p>Drag to turn. Each track spans two years around its own passage. Planet sizes are enlarged. The bright segment precedes the selected time. Display positions interpolate two-day samples. The table uses velocities as well to refine the minima.</p>`,
 `<div class=ey>Closest approach to the Sun</div><h2>${w.name}</h2>
 ${stat('Perihelion · TDB',q.tdb.slice(0,10))+stat('Distance',fmt(q.au,4)+' AU')+stat('Speed',fmt(q.relative,2)+' km/s')+stat('Solar escape speed',fmt(q.escape,2)+' km/s')+stat('Two-body excess speed',fmt(q.excess,2)+' km/s')}
 <p>Subtract the local escape speed squared from the measured speed squared. The square root estimates the speed left far from the Sun if it were the only source of gravity.</p>
 <h3>Planet encounters</h3>${e.slice(1).map(r=>stat(r.body+' · '+r.tdb.slice(0,10),fmt(r.au,4)+' AU')).join('')}
 <p>Each minimum uses the planet and visitor at the same time. A crossing of the projected paths alone says little about their separation.</p>
 ${which21===2?'<h3>Ice and gas</h3><p>At 3.32 AU, Webb’s NIRSpec team found about 8 ± 1 CO₂ molecules per H₂O molecule in the coma. CO, OCS, water ice and dust also appeared. The escaping gas can differ from the solid nucleus.</p>':''}
 <div class=row><button id=skyvis21>Locate on Dec 12 ↗</button>${go21(74,'Io light time')}</div>`);
 $('skyvis21').onclick=()=>jump18(w.name);
 let redraw=orbitDrag16($('vis21'),proj=>{
  let {g,line,dot,say}=tenPlot('vis21'),j=clamp((at21-w.start)/2,0,n-1),h=Math.min(n-2,Math.floor(j));
  let points=w.p.map(a=>a[h].map((v,k)=>v+(a[h+1][k]-v)*(j-h))),origin=zoom21===2?points[5]:[0,0,0];
  let s=[342/Math.max(5.7,...w.p[0].map(x=>Math.hypot(...x))),150,428][zoom21],p=v=>{let [x,y]=proj(v.map((k,i)=>k-origin[i]));return [450+s*x,385-s*y]},dist=(a,b)=>Math.hypot(...a.map((v,i)=>v-b[i]));
  for(let i=1;i<6;i++){g.beginPath();for(let a of w.p[i])g.lineTo(...p(a));g.lineWidth=1.9;g.strokeStyle=cols[i]+'66';g.stroke()}
  for(let i=1;i<n;i++)line(...p(w.p[0][i-1]),...p(w.p[0][i]),i<=j?sea20:'#458992',i<=j?4:2);
  for(let i of [0,5,4,3,2,1]){
   let [x,y]=p(i?points[i]:[0,0,0]);beam21(g,x,y,cols[i],[9,3,4,5,4,8][i]);if((i===5||i===3&&zoom21===1||!i&&zoom21===1)&&x<790&&y<738)say(names[i],x+12,y+26,cols[i],21)
  }
  let [x,y]=p(points[0]);beam21(g,x,y,sea20,7);if(x>6&&x<894&&y>12&&y<749)say(q.object,x+13,y-16,sea20,24);else say('Visitor outside view',28,80,sea20,21);
  let r=[Math.min(5,Math.floor(183/s)),1,.25][zoom21];line(28,736,28+r*s,736,'#eff5ff',3);say(r+' AU',43+r*s,744);say(time(at21)+'   TDB',28,42,'#f4f9ff',25);
  html('viswhen21',stat('Distance at selected date','Sun  '+fmt(dist(points[0],[0,0,0]),2)+' AU   ·   Jupiter  '+fmt(dist(points[0],points[5]),2)+' AU'))
 });$('vtime21').oninput=e=>{at21=+e.target.value;redraw()}
}
function blend21(){
 let a=take21('blend'),v=rowObjects(a.est).filter(r=>r.method===method21),b=rowObjects(a.peaks);
 tab(menu16()+`<div class=ey>Webb · Sagittarius B2</div><h2>Two lights in one aperture</h2>
 <p>B 452 lies near the center of each cutout. A second peak is visible to its right in the top row. All six cutouts retain their mosaic orientation and span about 1.5″.</p>
 <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px">${['b212','b212a','b212b','b480','b480a','b480b'].map((k,i)=>`<div><img src="${a.images[k]}" style="width:100%;image-rendering:pixelated" alt="B 452 in ${k}"><small>${['2024','2026 A','2026 B'][i%3]} · ${i<3?'2.12':'4.80'} μm</small></div>`).join('')}</div>
 <p>Each image has a separate contrast stretch. The two September 2026 visits are about five hours apart. The earlier comparison is September 2024.</p>
 <button onclick="inspect22=452;study(84)">Extra Webb visit ↗</button><h3>Angular gap in F212N</h3>${b.map((r,i)=>stat(['2024','2026 A','2026 B'][i],fmt(r.distance,3)+'″')).join('')}
 <p>Proximity in the sky does not establish a physical binary. The neighboring peak falls near the sky annulus used for the earlier Roman measurement.</p>`,
 `<div class=ey>Roman · October 2026</div><h2>Does the signal survive?</h2>
 <div class=row>${['single','dual','plane'].map((k,i)=>button14(['One source','Two sources','Two + slope'][i],"method21='"+k+"';study(77)",method21===k)).join('')}</div>
 <p>${({single:'A single stellar profile with a constant background.',dual:'Fit a second profile at the offset measured by Webb.',plane:'Fit the neighbor, allow a background slope and account for small shifts of the target.'})[method21]}</p>
 ${[184,213].map(j=>`<h3>F${j} · relative brightness</h3>${v.filter(r=>r.band===j).map(r=>stat(r.late===11?'Early pair · minutes apart':'WFI'+r.early+' → WFI02',pos21(r.percent,2)+'%')).join('')}`).join('')}
 <p>The early pair gives a check on detector differences. Its F184 discrepancy is substantial. Each longer comparison shares the same final image per band, so a repeat on another date is still needed.</p>
 <p>Each exposure supplies its own stellar profile from a separate half of the sample. The fits use the same 40 nearby controls as the aperture test where available. Fainter neighbors and spatial changes in the profile can still matter.</p>
 <div class=row><button onclick="watch20=452;study(71)">Inspect Roman pixels ↗</button>${go21(78,'The Brick')}</div>`)
}
function brick21(){
 let a=take21('brick'),s=rowObjects(a.stars).filter(r=>r.triple),r=s.find(k=>k.id===target21),v=rowObjects(a.offsets),names={mix:'Webb · 212 / 410 / 466',158:'Roman F158',184:'Roman F184',213:'Roman F213',182:'Webb F182M',187:'Webb F187N',212:'Webb F212N',405:'Webb F405N',410:'Webb F410M',466:'Webb F466N'};
 let detail=[65,22,24].includes(target21);
 tab(menu16()+`<div class=ey>G0.253+0.016 · Galactic center</div><h2>Through the Brick</h2>
 <select id=layers21 aria-label="Image band" ${css21}></select>${scopeCanvas('field21',820,820)}
 <p>Tap a ring to inspect a source. North is up. East is left. The 21″ field combines Webb observations from August 2022 with Roman data from October 2026. Each layer has its own stretch. Purple pixels lack data.</p>
 <p>${tag17(sea20,'144 shared positions')} ${tag17(amber20,'Three detailed checks')}</p>
 <button onclick="jump18('The Brick')">View direction in 3D ↗</button>`,
 `<div class=ey>Two infrared colors</div><h2>Brick ${target21}</h2><div class=row>${[22,24,65].map(i=>button14('Brick '+i,'target21='+i+';study(78)',target21===i)).join('')}</div>
 <select id=brickid21 aria-label="Brick target" ${css21}></select>
 ${stat('Approx. RA / Dec',fmt(r.ra,5)+'° / '+fmt(r.dec,5)+'°')+stat('F466N / F410M signal',fmt(10**(-.4*r.cof),3))+stat('Wider aperture',fmt(10**(-.4*r.cow),3))+stat('Roman F158 / F213',fmt(10**(-.4*r.wff),3))}
 ${detail?`<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px">${[212,410,466].map(k=>`<div><img src="${a.details[target21+'_'+k]}" alt="Detail in ${k}" style="width:100%"><small>${names[k].split(' ')[1]}</small></div>`).join('')}</div>
 ${stat('Peak shift · 2.12 to 4.10 μm',fmt(v.find(k=>k.id===target21&&k.start===212).offset_arcsec,3)+'″')}<p>${target21===65?'The strongest apparent dip changes peak position with wavelength. Crowding could mix the light of several stars.':'The peaks line up within one 0.021″ display sample. This makes the color easier to interpret.'} Each detailed cutout spans 1.36″.</p>`:''}
 <button onclick="inspect22=[24,22,68].includes(target21)?target21:24;study(84)">Check October repeats ↗</button><h3>Is 4.66 μm unusually faint?</h3>
 <p>Gold points mark the three largest deficits among the shared detections. Carbon monoxide gas and ice can absorb here. A two-filter ratio alone cannot identify a molecule or measure ice abundance.</p>
 ${scopeCanvas('dots21',660,385)}
 <p>Across 144 sources the Roman color and Webb deficit have a modest rank correlation of 0.287. A wider aperture gives 0.249. Filtering out crowded or faint sources changes which stars enter this test.</p>`);
 const choose=i=>{target21=+i;study(78)};
 select19('layers21',Object.entries(names).sort((a,b)=>b[0].localeCompare(a[0])),filter21,k=>{filter21=k;study(78)});select19('brickid21',s.map(k=>[k.id,'Brick '+k.id]),target21,choose);
 let c=tenPlot('field21'),im=new Image(),pts=s.map(k=>[(k.x+.5)*820/241,(k.y+.5)*820/241]),col=k=>[22,24,65].includes(k.id)?amber20:sea20;
 im.onload=()=>{c.g.drawImage(im,0,0,820,820);pts.forEach(([x,y],i)=>halo19(c.g,x,y,6,col(s[i])+'b0',1.8));let [x,y]=pts[s.indexOf(r)];halo19(c.g,x,y,20,'white',3);c.say('#'+r.id,clamp(x+22,12,732),clamp(y-18,32,782),'white',24);c.line(23,789,100,789,'white',4);c.say('2″',116,798,'white',22)};im.src=a.pix[filter21];
 let d=tenPlot('dots21'),p=s.map(k=>[55+(k.wff+1)*540/4.3,310-(k.cof+.6)*270/2.2]);
 for(let i=0;i<4;i++){d.line(55,310-i*62,627,310-i*62);d.say(fmt(i*.5-.6,1),6,316-i*62,undefined,16)}
 d.say('Webb deficit · mag',55,27);d.say('Roman color · mag',233,375);
 for(let i=-1;i<=3;i++)d.say(String(i),51+(i+1)*540/4.3,337);
 p.forEach(([x,y],i)=>d.dot(x,y,col(s[i])+'c5',4));halo19(d.g,...p[s.indexOf(r)],10,'white',2);
 for(let [cv,points] of [[c.cv,pts],[d.cv,p]])cv.onclick=e=>{let b=cv.getBoundingClientRect(),i=pick21(points,(e.clientX-b.left)*cv.width/b.width,(e.clientY-b.top)*cv.height/b.height);if(i>=0)choose(s[i].id)}
}
function pulses21(){
 let a=rows21('pulse'),r=a[pulse21],i=a.findIndex(k=>k.name==='J0437-4715'),j=a.findIndex(k=>k.name==='J0534+2200');
 tab(menu16()+`<div class=ey>ATNF · 156 radio pulsars</div><h2>What slows a clock?</h2>
 ${scopeCanvas('spin21',820,712)}
 <p>Drag to rotate. Tap a point to select it. Radius is compressed using the square root of distance. Rings mark 0.5, 2 and 8 kpc in the Galactic plane around the Sun.</p>
 <p>${tag17(sea20,'Below 50%')} ${tag17(amber20,'50–100%')} ${tag17('#fe92b3','Over 100%')}</p>`,
 `<div class=ey>Apparent spin change</div><h2>${r.name}</h2>
 <div class=row>${[[27,'Wide binary'],[i,'Nearby clock'],[j,'Crab']].map(([k,v])=>button14(v,'pulse21='+k+';study(79)',pulse21===k)).join('')}</div>
 <select id=pulses21 aria-label="Select pulsar" ${css21}></select>
 ${stat('Parallax',fmt(r.px,3)+' ± '+fmt(r.err,3)+' mas')+stat('Inferred distance',fmt(r.pc,1)+' pc')+stat('Transverse speed',fmt(r.speed,1)+' km/s')+stat('Spin period',fmt(r.ms,5)+' ms')+stat('Observed period derivative',r.pdot.toPrecision(4)+' × 10⁻²⁰')+stat('Motion contribution',r.shk.toPrecision(4)+' × 10⁻²⁰')}
 <h3>${fmt(r.pct,2)}% of the observed rate</h3>
 <p>The path to a sideways-moving pulsar gradually lengthens. The resulting delay increases the apparent period. This is the Shklovskii effect.</p>
 ${stat('Vary only parallax by 1σ',fmt(r.low,2)+' to '+fmt(r.high,2)+'%')}
 <p>${r.pct>100?'The motion term exceeds the measured rate. A long-period binary was independently identified here. Its acceleration can offset the apparent slowdown.':'Separating the intrinsic spin change also requires the relative acceleration of Earth and the pulsar, including any companion or cluster.'}</p>
 <div class=row><button id=pulsemap21>Light horizons ↗</button>${go21(15,'Crab images')}</div>`);
 let pts=[];function set(k){pulse21=+k;study(79)}
 select19('pulses21',a.map((x,i)=>[i,x.name+' · '+fmt(x.pc,0)+' pc']),pulse21,set);$('pulsemap21').onclick=()=>jump18(r.name);
 orbitDrag16($('spin21'),proj=>{
  let {g,dot,say,line}=tenPlot('spin21'),s=302/Math.sqrt(Math.max(...a.map(x=>x.pc))),p=v=>{let [x,y]=proj(v);return [410+s*x,356-s*y]};
  for(let d of [500,2000,8000]){g.beginPath();for(let i=0;i<=96;i++)g.lineTo(...p([Math.sqrt(d)*cos(i*pi/48),Math.sqrt(d)*sin(i*pi/48),0]));g.strokeStyle='#293c56';g.lineWidth=2;g.stroke()}
  pts=a.map(x=>{let l=x.l*rad,b=x.b*rad,k=Math.sqrt(x.pc);return p([k*cos(l)*cos(b),k*sin(l)*cos(b),k*sin(b)])});
  line(410,356,...pts[pulse21],'#addeeb88',2);beam21(g,410,356,'#ffdfac',6);say('Sun',424,382);
  a.forEach((x,i)=>beam21(g,...pts[i],x.pct>100?'#fe92b3':x.pct>=50?amber20:sea20,x.pct>=50?5:2.8));
  let [x,y]=pts[pulse21];halo19(g,x,y,15,'white',2.5);say(r.name,clamp(x+16,10,600),clamp(y-15,36,674),'white',23)
 },(x,y)=>{let k=pick21(pts,x,y);if(k>=0)set(k)})
}
function sats21(){
 let a=take21('sat'),s=rowObjects(a.rows),r=s[sat21],k=side21?'Giants':'Full';
 let calc=()=>{
  for(let t of s){
   t.original??=[t.z+761,t.Full,t.Giants];let [z,f,b]=t.original,radial=-301*z/t.d;
   t.z=z-dist21;t.Full=radial+(f-radial)*dist21/761;t.Giants=radial+(b-radial)*dist21/761;
   t.FullRes=t.vlos_systemic-t.Full;t.GiantsRes=t.vlos_systemic-t.Giants;t.swing=Math.abs(t.Full-t.Giants)
  }
 };calc();
 tab(menu16()+`<div class=ey>Local Group · 32 satellites</div><h2>Andromeda from the sidelines</h2>
 <div class=row>${['Full sample','Supergiants'].map((n,i)=>button14(n,'side21='+i+';study(80)',side21===i)).join('')}</div>
 ${scopeCanvas('sats21',840,760)}
 <div id=selDist21></div><input type=range min=738 max=795 value="${dist21}" id="distance21" aria-label="Distance to M31 in kpc" ${css21}>
 <div class=row>${[761,784].map(d=>button14(d+' kpc','dist21='+d+';study(80)',d===dist21)).join('')}</div>
 <p>Turn the system or tap a satellite. The rings show radii of 100, 200 and 300 kpc in the sky plane through M31. Color shows radial motion left after subtracting the chosen projection of M31’s velocity.</p>
 <p>${tag17(sea20,'Toward us')} ${tag17(amber20,'Away from us')}</p>`,
 `<div class=ey>Line of sight</div><h2>${r.name}</h2>
 <select id=satpick21 aria-label="Choose satellite" ${css21}></select>
 <div id=perspective21></div>
 <p>Positive gaps mean the supergiant projection leaves a smaller root mean square residual. Near and far refer to the two sides of the sky plane through M31. Move the distance slider to change the split.</p>
 <p>At 761 kpc most of the difference comes from the near side. A few galaxies switching sides can reverse the far-side result. These small groups share distance uncertainties and may contain streams. This comparison cannot settle the merger question.</p>
 <div class=row>${go21(73,'M31 paths')+go21(16,'Satellite catalog')}</div>`);
 function set(i){sat21=+i;study(80)}select19('satpick21',s.map((x,i)=>[i,x.name]),sat21,set);
 let info=()=>{
  let gaps=[s,s.filter(t=>t.z<0),s.filter(t=>t.z>=0)].map((v,i)=>{
   let rms=k=>Math.sqrt(v.reduce((n,t)=>n+t[k]**2,0)/v.length);
   return stat(['All','Near side','Far side'][i]+' · '+v.length,pos21(rms('FullRes')-rms('GiantsRes'),2)+' km/s')
  });
  html('selDist21',stat('Distance to Andromeda',dist21+' kpc'));
  html('perspective21',stat('Observed line of sight',pos21(r.vlos_systemic)+' km/s')+stat('Full sample projection',pos21(r.Full)+' km/s')+stat('Supergiant projection',pos21(r.Giants)+' km/s')+stat('Difference',fmt(r.swing,1)+' km/s')+stat('Remaining radial speed',pos21(r[k+'Res'])+' km/s')+'<h3>RMS gap by depth</h3>'+gaps.join(''))
 };info();
 let pts=[],redraw=orbitDrag16($('sats21'),proj=>{
  let {g,say,line}=tenPlot('sats21'),p=v=>{let [x,y]=proj(v);return [420+.94*x,380-.94*y]};
  for(let d of [100,200,300]){g.beginPath();for(let i=0;i<=96;i++)g.lineTo(...p([d*cos(i*pi/48),d*sin(i*pi/48),0]));g.strokeStyle='#374865';g.lineWidth=1.6;g.stroke()}
  pts=s.map(a=>p([a.east,a.north,a.z]));line(420,380,...pts[sat21],'#ccdaf580',2);
  beam21(g,420,380,'#dfedff',9);say('M31',440,411);
  s.forEach((x,i)=>beam21(g,...pts[i],x[k+'Res']<0?sea20:amber20,4+Math.min(5,Math.abs(x[k+'Res'])/45)));
  let [x,y]=pts[sat21];halo19(g,x,y,16,'white',2);say(r.name,clamp(x+20,12,580),clamp(y-22,38,739),'white',24)
 },(x,y)=>{let i=pick21(pts,x,y);if(i>=0)set(i)});$('distance21').oninput=e=>{dist21=+e.target.value;calc();info();redraw()}
}
function bao21(){
 let d=take21('bao'),a=rowObjects(d.data),r=a[ruler21],colors={DM:sea20,DH:amber20,DV:violet20},label={DM:'Across the sky',DH:'Along the sightline',DV:'Volume average'},kind=k=>k.kind.slice(0,2);
 tab(menu16()+`<div class=ey>DESI DR2 · galaxy and quasar clustering</div><h2>A ruler from the early universe</h2>
 ${scopeCanvas('rule21',850,665)}
 <p>${Object.keys(colors).map(k=>tag17(colors[k],label[k])).join(' ')}</p>
 <p>Tap a measurement. Lines show the best fit to all 13 ratios. Lower points show the residuals in units of each measurement’s own error. The fit includes correlations.</p>`,
 `<div class=ey>${label[kind(r)]}</div><h2>Redshift ${r.z}</h2><select id=measure21 aria-label="BAO measurement" ${css21}></select>
 ${stat('Distance / sound horizon',fmt(r.ratio,3)+' ± '+fmt(r.err,3))+stat('Model',fmt(r.fit,3))+stat('Difference',pos21(r.resid,2)+' σ')+stat('DES supernovae within Δz < 0.025',r.events)}
 <p>A preferred separation left by early sound waves acts as a ruler. Distances here are ratios to the sound horizon at the end of baryon drag. The orange curve is c divided by the expansion rate, in the same units.</p>
 <h3>Flat universe with a cosmological constant</h3>
 ${stat('Matter fraction',fmt(d.om,4)+' ± '+fmt(d.err[0],4))+stat('c / (H₀ rᵈ)',fmt(d.F,3)+' ± '+fmt(d.err[1],3))+stat('χ² / degrees of freedom',fmt(d.chi,2)+' / 11')}
 <p>Matter includes ordinary and dark matter. This fit cannot separate them or independently fix H₀ and the ruler length. The supernovae are a separate timing sample.</p>
 <div class=row>${r.events?'<button id=near21>Open nearest supernova in redshift ↗</button>':go21(75,'Cosmic clocks')}</div>`);
 let set=i=>{ruler21=+i;study(81)};select19('measure21',a.map((k,i)=>[i,'z '+k.z+' · '+label[kind(k)]]),ruler21,set);
 if(r.events)$('near21').onclick=()=>{sn20=rowObjects(series20('stretch').events).sort((u,v)=>Math.abs(u.z-r.z)-Math.abs(v.z-r.z))[0].cid;chart20=false;openField(75)};
 let {cv,g,line,dot,say}=tenPlot('rule21'),x=z=>70+300*z,y=v=>442-9.3*v;
 for(let i=0;i<=40;i+=10){line(70,y(i),812,y(i));say(String(i),21,y(i)+7)}
 say('Distance / ruler length',70,35);say('Residual · σ',70,494);
 for(let t of [-2,0,2]){line(70,557-20*t,812,557-20*t);say(String(t),31,564-20*t)}
 for(let j=0;j<=2.4;j+=.5)say(String(j),x(j)-6,635);say('Redshift',705,635);
 let m=0,h=0;for(let i=0;i<=244;i++){let z=i*.01,u=d.F/Math.sqrt(d.om*(1+z)**3+1-d.om),v=m+(h+u)*.005;if(i){line(x(z-.01),y(m),x(z),y(v),sea20+'aa',3);line(x(z-.01),y(h),x(z),y(u),amber20+'aa',3);m=v}h=u}
 let pts=a.map((k,i)=>{let X=x(k.z),Y=y(k.ratio),Z=557-20*k.resid,c=colors[kind(k)];line(X,y(k.ratio-k.err),X,y(k.ratio+k.err),c,3);dot(X,Y,c,6);dot(X,Z,c,5);if(i===ruler21){halo19(g,X,Y,14,'white',2);halo19(g,X,Z,12,'white',2)}return [X,Y]});
 cv.onclick=e=>{let b=cv.getBoundingClientRect(),i=pick21(pts.concat(a.map(k=>[x(k.z),557-20*k.resid])),(e.clientX-b.left)*850/b.width,(e.clientY-b.top)*665/b.height);if(i>=0)set(i%a.length)}
}
