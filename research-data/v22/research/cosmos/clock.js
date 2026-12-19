let linkDb=null,edgeKey='goods-s-mediumjwst_20086025',gravKey='draco_1',apTen=40,dyClock;
function clockDB(){return linkDb??=load('orbitClock')}
function benchNav(){return '<div class=row><button onclick="study(33)">Exposure test</button><button onclick="study(34)">Galaxy gravity</button><button onclick="study(35)">Hydrogen lines</button><button onclick="openPlanets(&quot;HD 80606&quot;)">Extreme orbit</button></div>'}
function tenPlot(id){
 const cv=$(id),g=cv.getContext('2d');g.fillStyle='#040b18';g.fillRect(0,0,cv.width,cv.height);
 function line(x,y,u,v,c='#26374e',w=1.4){g.beginPath();g.moveTo(x,y);g.lineTo(u,v);g.strokeStyle=c;g.lineWidth=w;g.stroke()}
 function dot(x,y,c='#7ae9d9',r=5){g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,2*pi);g.fill()}
 function say(s,x,y,c='#b7cfe2',n=22){g.font=n+'px system-ui';g.fillStyle=c;g.fillText(s,x,y)}
 return {cv,g,line,dot,say}
}
function compareFrames(){
 let q=load('extraLight'),p=load('pixelCheck'),k=trackId,L=k===221?0:1,rows=rowObjects(p.rows).map((v,j)=>({...v,j})).filter(v=>v.label===k),model=rowObjects(p.motions).find(v=>v.label===k),check=rowObjects(q.trials).filter(v=>v.label===k),v=check[0],a=rowObjects(p.compare).find(r=>r.label===k&&r.ap===apTen),r=rowObjects(q.flux).filter(t=>t.label===k&&t.radius===apTen/100&&t.first>=6);
 tab(benchNav()+`<div class=ey style="margin-top:18px">COSMOS / 2023–2026</div><h2>Does the star really fade?</h2><div class=row>${[221,111].map(i=>'<button class="'+(i==k?'on':'')+'" onclick="trackId='+i+';study(33)">WFI '+i+'</button>').join('')}<button onclick="study(30)">23-year track ↗</button></div>`+scopeCanvas('testSix',960,658)+`<p>Top row · Webb. Bottom row · Roman. Each panel spans 4.04″, north up and east left. The contrast adjusts separately in each panel.</p><h3>Inside the two Webb mosaics</h3><div class=row><label>Radius <select id=photRad>${[16,28,40,60].map(i=>opt(i,(i/100)+'″')).join('')}</select></label></div>`+scopeCanvas('testExp',960,416)+`<p>Each dot is a calibrated F115W exposure. The gold bar marks the mosaic. Gray dots have missing pixels in the core and are excluded from the median. Select an exposure below to inspect it.</p><div class=row><select id=chipTen aria-label="Detector exposure">${rows.map((o,i)=>opt(i,o.day+' · '+o.detector+' · '+(i+1))).join('')}</select></div><div style="display:flex;gap:14px;align-items:center"><canvas width=188 height=188 id=chipCrop style="width:34%;border-radius:10px"></canvas><div id=chipVals style="flex:1;min-width:0;overflow-wrap:anywhere"></div></div>`,
 `<div class=ey>Webb / F115W · 2023 ÷ 2025</div><h2>${fmt(a.mosaic,3)}× → ${fmt(a.median,3)}×</h2><p>The individual exposures show a much smaller change. We cannot establish intrinsic variability from the mosaics.</p>`+stat('Mosaic ratio',fmt(a.mosaic,3))+stat('Exposure medians',fmt(a.median,3))+stat('Exposure means',fmt(a.mean,3))+stat('All exposures · medians',fmt(a.allmed,3))+'<h3>A motion prediction tested</h3>'+stat('Fixed prediction · E / N',fmt(v.pred_e,1)+' / '+fmt(v.pred_n,1)+' mas')+stat('Matched grids · E / N',fmt(v.east,1)+' / '+fmt(v.north,1)+' mas')+stat('Vector miss',fmt(v.miss,2)+' mas')+stat('Native pixels · miss',fmt(model.miss,2)+' mas')+stat('Reference radius · 95%',fmt(v.ref95,1)+' mas')+`<p>Tested using the 2023 and 2025 F115W mosaics omitted from the fit. The 2023 epoch overlaps the original observing program. Reference scatter is an empirical check.</p><h3>Roman F158 · relative brightness</h3>`+r.map(t=>stat((t.first===6?'Oct':'Nov')+' / Dec · '+t.N+' controls',fmt(t.relative,3)+' ×')).join('')+'<p>Each ratio is divided by the median for compact neighbors. The selected radius applies to both telescopes.</p><button onclick="sightline(trackId)">Show Milky Way direction ↗</button><details><summary>Other motion checks</summary>'+check.slice(1).map(t=>stat(t.mode+' · miss',fmt(t.miss,2)+' mas')).join('')+'<p>Alternate epochs and bands share data. Flux differences can arise from pixel rejection, sampling and calibration.</p></details>');
 let im=new Image(),im2=new Image(),plot=tenPlot('testSix');
 im.onload=()=>{for(let i=0;i<6;i++){let x=11+i%3*316,y=10+Math.floor(i/3)*325;plot.g.drawImage(im,i*101,L*101,101,101,x,y,293,293);plot.say(['2023 · F115W','2025 · F115W','2025 · F356W','Oct 2026 · F158','Nov 2026 · F158','Dec 2026 · F158'][i],x+7,y+316,i<3?'#79decc':'#f9bf87',21)}};
 im.src=q.image;
 function chip(){let t=rows[+$('chipTen').value],g=$('chipCrop').getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(im2,t.j*47,0,47,47,0,0,188,188);html('chipVals',stat('Flux · nJy',fmt(t['nJy'+apTen],1))+stat('Missing core pixels',t.core_bad)+'<small>Detector orientation · '+t.product+'</small>')}
 im2.onload=()=>{if(plot.cv.isConnected)chip()};im2.src=p.plates;$('chipTen').onchange=chip;$('photRad').value=apTen;$('photRad').onchange=e=>{apTen=+e.target.value;compareFrames()};
 let {line,dot,say}=tenPlot('testExp'),h=apTen,all=rows.map(v=>v['nJy'+h]).concat([a.m23,a.m25]),lo=Math.min(...all)*.93,hi=Math.max(...all)*1.05,y=f=>330-258*(f-lo)/(hi-lo);
 for(let i=0;i<=3;i++){let f=lo+i*(hi-lo)/3;line(118,y(f),906,y(f));say(fmt(f,0),18,y(f)+6)}
 say('F115W   /   nJy',18,35);say('●   exposure',475,35,'#7de1cf');say('━   mosaic',731,35,'#ffc07a');
 for(let i of [0,1]){let x=315+i*395,f=i?a.m25:a.m23,a1=rows.filter(v=>v.day.startsWith(i?'2025':'2023'));line(x-130,y(f),x+130,y(f),'#ffc07a',5);say(i?'2025':'2023',x-30,385);a1.forEach((v,j)=>dot(x+36*(j-(a1.length-1)/2),y(v['nJy'+h]),v.core_bad?'#66728b':'#78f2db',9))}
}
function energyBlock(a,e,T){
 let half=(Math.acos(e)-e*Math.sqrt(1-e*e))/pi,ratio=(1+e)/(1-e);
 return '<h3>When half the starlight arrives</h3>'+stat('Time near closest approach',fmt(100*half,3)+'% of one orbit')+(T?stat('Duration',fmt(T*24*half,2)+' hours'):'')+stat('Peak / minimum flux',fmt(ratio**2,2)+' ×')+stat('Peak / minimum tidal pull',fmt(ratio**3,2)+' ×')+stat('Light-time swing',fmt(2*a*e*499.004784,2)+' s')+'<p class=warn>Constant luminosity and a Kepler ellipse. Half the incident energy arrives in a 180° arc centered at closest approach. A catalog zero may be assumed.</p>'
}
function sunEnergy(i){let s=rowObjects(clockDB().sun)[i-1];return energyBlock(s.pl_orbsmax,s.pl_orbeccen,s.pl_orbper)+'<button onclick="openPlanets(&quot;HD 80606&quot;)">See HD 80606 b ↗</button>'}
function orbitClockPanel(p){
 if(p.shape==null)return '<p>Orbit shape unconstrained in this selection. The circle is a placeholder.</p>';
 return energyBlock(p.a,p.shape,p.days)+(p.pl_name==='HD 80606 b'?'<h3>Atmospheric response</h3><p>Webb NIRSpec followed a 21-hour interval around eclipse. CO and methane absorption appeared as the emission spectrum changed. The stellar energy curve describes the input. Atmospheric circulation and cooling affect the response.</p><a target=_blank rel=noopener href="https://arxiv.org/abs/2407.12456">Webb spectroscopy ↗</a>':'')
}
function solveE(M,e){
 M=Math.atan2(sin(M),cos(M));let E=e<.8?M:Math.sign(M)*pi;
 for(let j=0;j<16;j++){let dx=(E-e*sin(E)-M)/(1-e*cos(E));E-=dx;if(Math.abs(dx)<1e-11)break}return E
}
function fluxCurve(p,angle){
 let cv=$('season10');if(!cv)return;cv.hidden=p.shape==null;$('ins10').hidden=cv.hidden;if(cv.hidden)return;
 let e=p.shape,{line,say,dot}=tenPlot('season10'),M=Math.atan2(sin(angle),cos(angle)),range=Math.max(.08,2*Math.log((1+e)/(1-e))),y=E=>171-108*2*Math.log((1+e)/(1-e*cos(E)))/range;
 let box=t=>44+436*(1+t/pi),m=Math.acos(e)-e*Math.sqrt(1-e*e),g=cv.getContext('2d');
 g.fillStyle='#9d6c32a8';g.fillRect(box(-m),54,box(m)-box(-m),121);
 line(44,172,916,172);line(480,50,480,176,'#f1bb76',2);
 let prev;for(let i=0;i<=260;i++){let u=(i/130-1)*pi,q=[box(u),y(solveE(u,e))];if(i)line(...prev,...q,'#71e8d7',3);prev=q}
 dot(box(M),y(solveE(M,e)),'#fff5c4',8);say('Stellar flux   /   log scale',33,32);say('Half the energy in gold',615,32,'#ffc47e');say('Farthest',34,210);say('Closest',435,210);say('Farthest',820,210);
 let ratio=1-e*cos(solveE(M,e));txt('ins10',fmt(p.a*ratio,5)+' AU   ·   '+fmt(1/(ratio*ratio),4)+' × flux at a   ·   '+fmt(499.004784*p.a*ratio,2)+' light-seconds')
}

function hitPlot(cv,spots,f){cv.style.cursor='crosshair';cv.onclick=e=>{let b=cv.getBoundingClientRect(),x=(e.clientX-b.x)*cv.width/b.width,y=(e.clientY-b.y)*cv.height/b.height,near=35,best;for(let [u,v,k] of spots){let r=Math.hypot(x-u,y-v);if(r<near){best=k;near=r}}if(best!=null)f(best)}}
function markTen(g,x,y){g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.arc(x,y,14,0,2*pi);g.stroke()}
function gravityLens(k){gravKey=k;openField(34)}
function viewNeighbor(k){
 go(0);scale(3,true);gravMode=true;let j=points.findIndex(v=>v.key===k);if(j>=0)choose(j,true);if(narrow())$('right').classList.add('open');queue()
}
function massBench(){
 let gals=rowObjects(clockDB().gal),dis=rowObjects(clockDB().disk),defaultG=gals.find(q=>q.key===gravKey);
 tab(benchNav()+`<div class=ey style="margin-top:18px">Local volume / SPARC</div><h2>Gravity from light and motion</h2><div class=row><select id=gName aria-label="Dwarf galaxy">${gals.map(v=>opt(v.key,v.name)).join('')}</select><button id=narrowGal>31 tighter constraints</button></div>`+scopeCanvas('force10',980,680)+`<div class=row><label>Stellar mass per V-band light &nbsp; <b id=mlText></b></label><input aria-label="Stellar mass to light" type=range id=ml10 min=10 max=30 step=1 value=20></div><p>Teal points are rotating disk measurements. Gold points are galaxies with stellar dispersions. The white line is the disk relation. Change the assumed stellar mass or tap a point.</p><p class=warn>The tighter selection requires radius and dispersion errors at most 20% and a neutral hydrogen upper limit below 0.2 solar masses per solar V-band luminosity.</p>`,'');
 let slider=$('ml10'),only=false,focusD=null;$('gName').value=defaultG.key;
 function paint(){
  let {cv,g,line,dot,say}=tenPlot('force10'),ml=+slider.value/10,spots=[],v=gals.find(z=>z.key===gravKey),pred=x=>x/(-Math.expm1(-Math.sqrt(x/120))),px=x=>104+(x+16)*89,py=y=>610-(y+14)*78;
  txt('mlText',fmt(ml,1)+' × solar');txt('narrowGal',only?'Show all 94':'31 tighter constraints');
  say('Inferred acceleration   /   log₁₀ m s⁻²',35,40);
  for(let k=-16;k<=-7;k++){let a=px(k);line(a,68,a,610);say(k,a-17,637)}
  for(let k=-14;k<=-8;k++){let a=py(k);line(104,a,905,a);say(k,45,a+7)}
  say('Matter model   /   log₁₀ m s⁻²',334,672);g.save();g.beginPath();g.rect(99,50,811,561);g.clip();
  for(let t of dis){let a=px(t.x),b=py(t.y);dot(a,b,'#54ddce64',3.6);spots.push([a,b,t])}
  let last;for(let x=-16;x<=-7;x+=.04){let p=[px(x),py(Math.log10(pred(10**(x+12)))-12)];if(last)line(...last,...p,'#e8f5ff',2.3);last=p}
  let sample=gals.filter(o=>!only||o.subset),dev=sample.map(o=>Math.log10(o.g_half/pred(o.g1*ml))).sort((a,b)=>a-b);
  for(let o of sample){let x=px(Math.log10(o.g1*ml)-12),y=py(Math.log10(o.g_half)-12);dot(x,y,'#ffbd73',6);spots.push([x,y,o]);if(!focusD&&o===v)markTen(g,x,y)}
  if(focusD)markTen(g,px(focusD.x),py(focusD.y));g.restore();say('149 disks   ·   '+sample.length+' dispersions',565,40,'#f5bf7d');
  hitPlot(cv,spots,t=>{if(t.key){gravKey=t.key;$('gName').value=t.key;focusD=null}else focusD=t;paint()});
  let t=focusD,mid=Math.floor(dev.length/2),med=(dev[mid]+dev[(dev.length-1)>>1])/2;
  html('rhs',(t?'<div class=ey>SPARC · rotation</div><h2>'+t.name+'</h2>'+stat('Radius',fmt(t.radius_kpc,3)+' kpc')+stat('Baryonic model',(10**t.x).toExponential(2)+' m/s²')+stat('Observed',(10**t.y).toExponential(2)+' m/s²')+'<button id=rotTen>Rotation curve</button>':`<div class=ey>Velocity dispersion · LVDB</div><h2>${v.name}</h2>`+stat('Radius',fmt(v.r3_pc,1)+' pc')+stat('Star-only model',(v.g1*ml*1e-12).toExponential(3)+' m/s²')+stat('From stellar motions',(v.g_half*1e-12).toExponential(3)+' m/s²')+stat('Disk prediction',(pred(v.g1*ml)*1e-12).toExponential(3)+' m/s²')+stat('Motion / prediction',fmt(v.g_half/pred(v.g1*ml),2)+' ×')+stat('Neutral hydrogen',v.mass_HI!=null?'Detected · omitted':'No mass reported')+'<button id=findTen>Locate in 3D</button>')+'<h3>How sensitive is the result?</h3>'+stat('Median offset · '+sample.length+' galaxies',fmt(med,3)+' dex')+'<p>Disk points include gas and modeled stars. For dispersions, the horizontal axis uses half the modeled stellar mass inside the 3D half-light radius. The slider moves only those points.</p><p class=warn>A deviation alone cannot identify dark matter. Gas, tides, stellar binaries, geometry and departures from equilibrium can alter the result.</p>');
  if(t)$('rotTen').onclick=()=>rotationAt(t.name);else $('findTen').onclick=()=>viewNeighbor(v.key)
 }
 $('gName').onchange=e=>{gravKey=e.target.value;focusD=null;if(!gals.find(x=>x.key===gravKey).subset)only=false;paint()};slider.oninput=paint;$('narrowGal').onclick=()=>{only=!only;focusD=null;if(only&&!gals.find(v=>v.key===gravKey).subset){gravKey='draco_1';$('gName').value=gravKey}paint()};paint()
}
function spectralClock(k,z){
 if(!z)return '';
 dyClock??=new Map(rowObjects(clockDB().light).map(q=>[q.Unique_ID,q]));let q=dyClock.get(k);if(!q)return '';
 return '<h3>Light at emission</h3>'+stat('Cosmic age',fmt(q.age_gyr,3)+' Gyr')+stat('One Earth year spans',fmt(365.25/(1+z),2)+' source days')+stat('Hα expected',fmt(.65646*(1+z),4)+' µm')+stat('[O III] expected',fmt(.500824*(1+z),4)+' µm')+(.65646*(1+z)>5.10?'<p class=warn>Hα falls beyond the nominal JADES grating range. Check extended calibration and coverage before interpreting any ratio.</p>':'')+(q.joint?'<button onclick="edgeKey=points[chosen].name;openField(35)">Check hydrogen lines</button>':'')
}
function balmerBench(){
 let all=rowObjects(load('redCheck')),wide=false,five=false;
 tab(benchNav()+`<div class=ey style="margin-top:18px">JADES / NIRSpec · R ≈ 1,000</div><h2>Where the red light thins out</h2><div class=row><button id=redWide>Full sample</button><button id=redAp>Use 5 pixels</button><select aria-label="Source" style="max-width:100%" id=redKey></select></div>`+scopeCanvas('hydrogen10',980,644)+`<p>Each mark is one spectral record. Select a point to see the source. Gold marks Hα beyond 5.30 µm. The shaded area starts at the JADES nominal limit of 5.10 µm.</p><p class=warn>Both hydrogen lines must reach 5σ in both apertures. The apertures share light and calibration. Redshift, wavelength and sample selection change together.</p>`,'');
 function paint(){
  let {cv,g,line,say,dot}=tenPlot('hydrogen10'),sel=all.find(v=>v.Unique_ID===edgeKey)||all.at(-1);if(sel.ha_um<4.8||sel.ha_um>5.48)wide=true;
  let x0=wide?.6:4.8,x1=5.48,X=x=>95+835*(x-x0)/(x1-x0),Y=t=>545-438*Math.log(t/.4)/Math.log(64),spots=[],list=all.filter(q=>q.ha_um>=x0),ykey=five?'balmer5':'balmer3';
  txt('redWide',wide?'Zoom to red end':'Full sample');txt('redAp',five?'Use 3 pixels':'Use 5 pixels');
  html('redKey',list.slice().reverse().map(v=>opt(v.Unique_ID,v.Unique_ID)).join(''));$('redKey').value=sel.Unique_ID;
  say('Hα / Hβ   ·   '+(five?5:3)+' pixels',45,43);say('7 of 7 low above 5.30 µm',595,43,'#ffbf80');
  g.fillStyle='#49372770';g.fillRect(X(5.1),77,930-X(5.1),468);
  for(let k of [0.5,1,2,4,8,16]){line(95,Y(k),930,Y(k));say(k,30,Y(k)+7)}
  for(let k of wide?[1,2,3,4,5]:[4.8,4.9,5,5.1,5.2,5.3,5.4]){line(X(k),77,X(k),545);say(k,X(k)-15,581)}
  line(95,Y(2),930,Y(2),'#d69e6b',2);line(X(5.3),77,X(5.3),545,'#e89d6a',2);
  for(let q of list){let x=X(q.ha_um),y=Y(q[ykey]);if(y<77||y>545)continue;dot(x,y,q.edge?'#ffc27c':wide?'#65e2d4a8':'#74e4d4',q.edge?7:wide?4:6);spots.push([x,y,q])}
  markTen(g,X(sel.ha_um),Y(sel[ykey]));say('Observed Hα wavelength   /   µm',290,627);
  hitPlot(cv,spots,q=>{edgeKey=q.Unique_ID;paint()});
  html('rhs',`<div class=ey>Hydrogen / oxygen</div><h2 style="overflow-wrap:anywhere">${sel.Unique_ID}</h2>`+stat('Redshift',fmt(sel.z_Spec,4))+stat('Age of universe',fmt(sel.age_gyr,3)+' Gyr')+stat('Hα wavelength',fmt(sel.ha_um,4)+' µm')+stat('Hα / Hβ · 3 pixels',fmt(sel.balmer3,3)+' ± '+fmt(sel.ratioerr3,3))+stat('Hα / Hβ · 5 pixels',fmt(sel.balmer5,3)+' ± '+fmt(sel.ratioerr5,3))+stat('Hγ / Hβ · 5 pixels',fmt(sel.gb5,3))+stat('[O III] / Hβ · 5 pixels',fmt(sel.oxygen5,3))+'<button id=hLocate>Locate in deep universe ↗</button><h3>Why flag these seven?</h3><p>Of the 1,212 qualifying spectra through 5.30 µm, 27 fall below 2 in both extractions. All seven beyond that boundary do. Only seven of 41 spectra from 5.30 to 5.48 µm passed the cuts.</p><p class=warn>JADES extends the calibration to 5.48 µm. The pattern calls for an independent check. The formal errors assume independent fluxes and omit systematics. No dust correction is applied.</p><a href="https://academic.oup.com/mnras/article/549/4/stag939/8686486" target=_blank rel=noopener>JADES calibration · Appendix A ↗</a>');
  if(sel.ha_um>5.10)$('rhs').insertAdjacentHTML('afterbegin','<button class=on onclick="findLine(edgeKey||document.getElementById(&quot;redKey&quot;).value)">See 2D spectra &amp; images ↗</button>');
  $('hLocate').onclick=()=>{level(5,sel.Unique_ID);if(narrow())$('right').classList.add('open')}
 }
 $('redKey').onchange=e=>{edgeKey=e.target.value;paint()};$('redAp').onclick=()=>{five=!five;paint()};$('redWide').onclick=()=>{wide=!wide;if(!wide)edgeKey=all.at(-1).Unique_ID;paint()};paint()
}
let flightMap,lightMode=false,shellYears=50;
function inTransit(p){
 flightMap??=new Map(load('flightRange').data.map(r=>[r[0],r]));
 let t=flightMap.get(p.pl_name);if(!t)return '';
 return '<h3>While the light traveled</h3>'+stat('Elapsed orbits',fmt(t[1],2))+stat('Input range · orbit span',fmt(t[2],3))+'<p class=warn>Host distance divided by light speed and period. The range combines opposite catalog error limits. Constant periods are assumed. This does not specify today’s phase.</p>'+(p.sy_dist<25?'<button onclick="lightFromHost()">Nearby light sphere ↗</button>':'')
}
function lightFromHost(){go(0);scale(1);let j=points.findIndex(p=>p.host===hostName);if(j>=0){shellYears=Math.ceil(points[j].d*3.261563777);choose(j)}lightToggle()}
function lightToggle(){
 if(lightMode){scale(1);return}
 let id=points[chosen].id;scale(1);lightMode=true;let j=points.findIndex(e=>e.id==id);if(j>=0)choose(j);clock();refreshShell()
}
function refreshShell(){
 let n=0,h=0;for(let q of points)if(q.d*3.261563777<=shellYears){n++;if(q.host)h++}
 txt('shellRead',shellYears+' ly');txt('caption',fmt(n,0)+' catalog sources within '+shellYears+' light-years. Gold marks '+h+' entries linked to planet hosts inside the sphere. Fixed catalog distances.');queue()
}
function drawSphereTen(){
 let r=shellYears/3.261563777;
 ctx.save();for(let k=0;k<6;k++){
  let p=[];for(let i=0;i<=96;i++){let a=i*pi/48,t=k*pi/6;p.push(project([r*cos(a)*cos(t),r*cos(a)*sin(t),r*sin(a)]))}
  path(p,'#73f1de3b',1)
 }
 for(let k=-2;k<=2;k++){
  let p=[];for(let i=0;i<=96;i++){let a=i*pi/48,t=k*pi/6;p.push(project([r*cos(a)*cos(t),r*sin(a)*cos(t),r*sin(t)]))}
  path(p,k?'#76efe544':'#7fe8d8bc',k?1:1.7)
 }
 let q=project([0,0,0]);ring(q[0],q[1],r*S*zoom,'#93dbc77a');ctx.restore()
}
