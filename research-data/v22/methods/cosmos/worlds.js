let systems,hostName='TRAPPIST-1',cycleID=20186,hrPlanet='c',hrChoice=0;
function openPlanets(n){hostName=n;openField(9)}
function locateStar(){
 go(0);scale(2,true);choose(points.findIndex(r=>r.name===hostName),true);if(narrow())$('right').classList.add('open')
}
function systemIndex(){
 if(systems)return systems;
 let t=load('planets'),ec=new Map(clockDB().seq.data);systems=new Map();
 for(let row of t.data){
  let p=Object.fromEntries(t.columns.map((k,i)=>[k,row[i]]));
  if(!systems.has(p.hostname))systems.set(p.hostname,[]);
  p.a=p.pl_orbsmaxlim?null:p.pl_orbsmax||(!p.pl_orbperlim?p.kepler_au:null);
  p.shape=ec.get(p.pl_name);p.days=p.pl_orbperlim?null:p.pl_orbper;systems.get(p.hostname).push(p)
 }
 return systems
}
function planetLab(){
 let db=systemIndex(),ps=db.get(hostName),first=ps[0],idx=hostName==='TRAPPIST-1'?6:0;
 tab('<div class=ey>NASA Exoplanet Archive · 4,868 hosts / 6,477 entries</div><h2>'+hostName+'</h2><div class=row><input type=search placeholder="Find a star or planet" aria-label="Search planetary systems" id=lookup><select id=found aria-label="Matching systems"></select></div><div class=row id=planetPicks></div><canvas width=1100 height=610 id=worldView aria-label="Illustrative orbital spacing. Drag to change the viewing angle."></canvas><div class=row><button id=runWorld>▶ Play</button><input id=planetTime type=range min=0 max=1000 step=.01 value=0 aria-label="Simulated time"><span id=elapsed></span><button id=logWorld></button></div><div class=row><button id=nearTen>Closest approach</button><button id=farTen>Farthest</button><button onclick="openPlanets(&quot;HD 80606&quot;)">HD 80606 b</button></div><canvas width=960 height=234 id=season10 style="width:100%;margin-top:8px;border-radius:10px"></canvas><div id=ins10 style="color:#86e1d6"></div><p class=warn>Drag to rotate. Tap a planet to inspect it. Linear AU shows Kepler ellipses where available. Log spacing rescales each orbit. Starting angles, shared plane, orientation, colors and sizes are illustrative. Missing sizes use Kepler’s law where possible. Worlds without usable sizes are listed only. Dots without periods stay fixed.</p><div id=resonance></div>','');
 let cv=$('worldView'),g=cv.getContext('2d'),days=0,spin=-.34,pitch=.66,log=false,run=false,prev=0,picks=[],best=Math.min(...ps.map(p=>p.days||Infinity)),base=isFinite(best)?best:1,outer=Math.max(.000001,...ps.map(p=>p.a||0)),inner=Math.min(...ps.map(p=>p.a||Infinity));
 log=outer/inner>12;
 function choices(){
  let q=$('lookup').value.trim().toLowerCase().replace('kepler-90','koi-351'),items=q?[...db.keys()].filter(n=>n.toLowerCase().includes(q)||db.get(n).some(p=>p.pl_name.toLowerCase().includes(q))):[...new Set([hostName,'TRAPPIST-1','HD 80606','HD 20782','HR 8799','Proxima Cen','KOI-351','55 Cnc','TOI-700','HD 10180'])];
  $('found').replaceChildren(new Option(q?items.length+' matches':'Jump to a system',''),...items.slice(0,70).map(n=>new Option(n+' · '+db.get(n).length,n)))
 }
 choices();$('lookup').oninput=choices;$('lookup').onkeydown=e=>{if(e.key==='Enter'&&$('found').options[1])openPlanets($('found').options[1].value)};$('found').onchange=()=>{if($('found').value)openPlanets($('found').value)};
 function detail(){
  let p=ps[idx],v=(k,u='',n=3)=>p[k]==null?'—':(p[k+'lim']==1?'≤ ':p[k+'lim']==-1?'≥ ':'')+fmt(p[k],n)+u+(p[k+'_calc']?' *':'');
  html('planetPicks',ps.map((q,i)=>'<button class="'+(i===idx?'on':'')+'">'+q.pl_name.split(' ').at(-1)+'</button>').join(''));
  [...$('planetPicks').children].forEach((b,i)=>b.onclick=()=>{idx=i;detail();draw()});
  html('rhs','<div class=ey>'+p.discoverymethod+' · '+p.disc_year+'</div><h2>'+p.pl_name+'</h2>'+(p.pl_controv_flag?'<p class=amber>Disputed entry in the archive</p>':'')+stat('Orbital period',v('pl_orbper',' d',6))+stat('Semimajor axis',p.pl_orbsmax==null&&p.a?fmt(p.a,5)+' AU · Kepler':v('pl_orbsmax',' AU',6))+stat('Star → orbit at a',p.a?fmt(p.a*499.0048,2)+' light-sec':'—')+stat('Radius',v('pl_rade',' R⊕'))+stat('Mass value',v('pl_bmasse',' M⊕',4))+stat('Mass basis',p.pl_bmassprov||'—')+stat('Surface gravity estimate',v('gravity_earth',' × Earth'))+stat('Incident flux',v('pl_insol',' × Earth'))+stat('Equilibrium temperature',v('pl_eqt',' K'))+'<h3>Host star</h3>'+stat('Light travel',p.sy_dist?fmt(p.sy_dist*3.26156,2)+' years':'—')+stat('Effective temperature',v('st_teff',' K'))+stat('Stellar mass',v('st_mass',' M☉'))+'<p class=warn>* Archive calculation. M–R masses come from radius. Msini gives a projected mass. Temperatures depend on assumptions. Composite parameters may use different papers.</p><div class=row>'+(p.sy_dist?'<button onclick="locateStar()">Locate in Milky Way</button>':'')+'<button onclick="openField(10)">HR 8799 images →</button><button onclick="openField(13)">Gaia DR4</button></div><a href="https://exoplanetarchive.ipac.caltech.edu/overview/'+encodeURIComponent(p.hostname)+'" target="_blank" rel="noopener">Archive references ↗</a>')
  $('rhs').insertAdjacentHTML('beforeend',inTransit(p)+orbitClockPanel(p)+planetFlux(p.pl_name)+planetScale11(p));spectralLinks(p.pl_name);
  if(p.pl_rade>0&&(shadeSet??=new Set(load('shadows').planets.data.map(a=>a[0]))).has(p.pl_name)){
   $('rhs').insertAdjacentHTML('afterbegin','<button id=transit12>Test transit depth ↗</button>');
   $('transit12').onclick=()=>shadow12('exo',p.pl_name)}
  if($('hostRuler11'))$('hostRuler11').onclick=()=>{hostRuler11={name:p.pl_name,au:p.sy_dist,desc:'NASA Exoplanet Archive · host distance',extra:stat('Angular semimajor axis',fmt(p.a/p.sy_dist*1000,4)+' mas')};openField(38)};
 }
 function draw(){
  picks=[];g.fillStyle='#050c19';g.fillRect(0,0,1100,610);
  let grad=g.createRadialGradient(550,305,8,550,305,470);grad.addColorStop(0,'#20314b');grad.addColorStop(1,'#050c19');g.fillStyle=grad;g.fillRect(0,0,1100,610);
  for(let j=1;j<=210;j++){g.fillStyle=j%7?'#a7c9ff44':'#ffefcc66';g.fillRect(j*839%1100,(j*j*41)%607,j%3+1,1.6)}
  let R=Math.min(450,246/Math.max(.25,Math.hypot(sin(spin),sin(pitch)*cos(spin))))/Math.max(1,...ps.map(q=>1+(q.shape||0)));
  let ang=i=>2.4*i+.45+phaseShift+(ps[i].days?days/ps[i].days*2*pi:0);
  fluxCurve(ps[idx],ang(idx));
  $('nearTen').disabled=$('farTen').disabled=!ps[idx].days||ps[idx].shape==null;
  let orb=(r,t,e)=>{let x=r*(cos(t)-e),z=r*sin(t)*Math.sqrt(1-e*e),y=z*sin(pitch);return [550+x*cos(spin)-y*sin(spin),305+y*cos(spin)+x*sin(spin),z*cos(pitch)]};
  for(let [i,p] of ps.entries()){
   if(!p.a)continue;
   let e=p.shape||0,r=R*(log?.135+.865*Math.log(p.a/inner)/Math.max(1e-9,Math.log(outer/inner)):p.a/outer);if(outer===inner)r=R;
   g.strokeStyle=i===idx?'#7debd3':'#6586a392';g.lineWidth=i===idx?3:1.6;g.beginPath();for(let j=0;j<=180;j++){let [x,y]=orb(r,pi*j/90,e);g.lineTo(x,y)}g.stroke();
   if(i===idx&&p.shape!=null){let lim=Math.acos(e);g.beginPath();for(let z=-40;z<=40;z++){let [x,y]=orb(r,z*lim/40,e);g.lineTo(x,y)}g.strokeStyle='#ffbe78';g.lineWidth=5;g.stroke()}
   picks.push([...orb(r,solveE(ang(i),e),e),i])
  }
  let drawBody=([x,y,z,i])=>{
   let star=i<0,r=star?23:Math.min(19,8+Math.sqrt(ps[i].pl_rade||1)*2.3),col=star?(first.st_teff>6500?'#c7e7ff':first.st_teff<4000?'#ff975c':'#ffd279'):['#ed9d71','#b5d9f3','#7bcec5','#f3d295','#9db6ed','#ceb3e6','#8eefd7','#eeac99'][i%8];
   if(star||idx===i){let halo=g.createRadialGradient(x,y,r,x,y,r*5);halo.addColorStop(0,col+(star?'a0':'50'));halo.addColorStop(1,col+'00');g.fillStyle=halo;g.fillRect(x-r*5,y-r*5,r*10,r*10)}
   let a=g.createRadialGradient(x-r*.35,y-r*.4,.1,x,y,r);a.addColorStop(0,'#fff7df');a.addColorStop(.48,col);a.addColorStop(1,star?col:'#24354b');g.fillStyle=a;g.beginPath();g.arc(x,y,r,0,7);g.fill();
   if(!star){g.fillStyle=i===idx?'#89fbe1':'#e4eaf5';g.font='bold 23px system-ui';g.fillText(ps[i].pl_name.split(' ').at(-1),x+16,y-13)}
  };
  [...picks,[550,305,0,-1]].sort((a,b)=>a[2]-b[2]).forEach(drawBody);
  let target=picks.find(q=>q[3]===idx);
  if(target&&Math.hypot(target[0]-550,target[1]-305)<46){let [x,y]=target;g.beginPath();g.arc(x,y,10,0,2*pi);g.lineWidth=3;g.strokeStyle='#080e20';g.stroke();g.beginPath();g.arc(x,y,14,0,2*pi);g.strokeStyle='#7effec';g.stroke();g.fillStyle='#defff3';g.fillText('Orbit marker',x+40,y-44)}
  g.fillStyle='#a5bed4';g.font='21px system-ui';g.fillText(picks.length?'Largest a   '+fmt(outer,5)+' AU':'No orbital scale available',24,578);
  txt('elapsed',fmt(days,3)+' d');txt('logWorld',log?'Log spacing':'Linear AU');$('planetTime').value=days/base*100
 }
 let phaseShift=0;
 function jump(offset){let p=ps[idx];if(!p.days)return;phaseShift=offset-(2.4*idx+.45);days=0;draw()}
 $('nearTen').onclick=()=>jump(0);$('farTen').onclick=()=>jump(pi);
 let drag0;cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);drag0=[e.clientX,e.clientY,spin,pitch]};cv.onpointermove=e=>{if(!drag0)return;spin=drag0[2]+(e.clientX-drag0[0])*.01;pitch=clamp(drag0[3]+(e.clientY-drag0[1])*.012,-1.57,1.57);draw()};
 cv.onpointerup=e=>{if(drag0&&Math.hypot(e.clientX-drag0[0],e.clientY-drag0[1])<6){let b=cv.getBoundingClientRect(),near=45;for(let [x,y,z,i] of picks){let r=Math.hypot(x-(e.clientX-b.x)*1100/b.width,y-(e.clientY-b.y)*610/b.height);if(r<near){idx=i;near=r}}detail();draw()}drag0=null};cv.onpointercancel=()=>drag0=null;
 function tick(t){if(!run||!cv.isConnected||page!==1){run=false;if(cv.isConnected)txt('runWorld','▶ Play');return}if(t-prev>33){days=(days+base*Math.min(100,t-prev)/14000)%(10*base);prev=t;draw()}requestAnimationFrame(tick)}
 $('runWorld').disabled=!isFinite(best);$('runWorld').onclick=()=>{run=!run;txt('runWorld',run?'Ⅱ Pause':'▶ Play');if(run){prev=performance.now();requestAnimationFrame(tick)}};
 $('planetTime').oninput=e=>{days=+e.target.value*base/100;draw()};$('logWorld').onclick=()=>{log=!log;draw()};detail();draw();
 if(hostName==='TRAPPIST-1'){
 let [f,g,h]=ps.slice(-3).map(p=>p.days),guess=1/(2/g-1/f);
 html('resonance','<h3>Can two orbits predict a third?</h3><p>Use the known resonance of f, g and h. Twice the frequency of g minus the frequency of f estimates the frequency of h.</p>'+stat('1 ÷ (2 / '+g+' − 1 / '+f+')',fmt(guess,6)+' days')+'<details><summary>Reveal the archive value for h</summary>'+stat('Catalog period',fmt(h,6)+' days')+stat('Difference',fmt(Math.abs(h-guess)*1440,1)+' minutes')+'<a href="https://arxiv.org/abs/1703.04166">Luger et al. · K2 observations ↗</a></details>')
 }
}
function imagingLab(){
 let t=load('imaging'),a=t.test.find(v=>v.planet===hrPlanet),data=t.motion.filter(v=>v.planet===hrPlanet);
 tab('<div class=ey>Direct imaging · 1998 to 2023</div><h2>Four worlds around HR 8799</h2><div class=row>'+['Sky tracks','Webb image','Hubble image','Infrared flux'].map((v,i)=>'<button class="'+(hrChoice===i?'on':'')+'" onclick="hrChoice='+i+';imagingLab()">'+v+'</button>').join('')+'</div><div id=hrMain></div><div class=row>'+['b','c','d','e'].map((p,i)=>'<button class="'+(hrPlanet===p?'on':'')+'" onclick="hrPlanet=this.textContent;imagingLab()">'+p+'</button>').join('')+'<button class=on onclick="openField(14)">Gravity model →</button><button onclick="openPlanets(&quot;HR 8799&quot;)">Catalog</button></div><p class=warn>The public images have different scales and orientations. The plot uses published astrometry, with east left and north up. Segments connect observations across gaps. The star in Webb’s image is a symbol.</p>',
 '<div class=ey>Prediction test · HR 8799 '+hrPlanet+'</div><h2>Where would Webb see it?</h2><p>Use '+a.n+' Keck positions through 2014. Extend a straight line or rotate the planet around the star at constant apparent angular speed. Compare each estimate with Webb’s 2023 position.</p>'+stat('Straight-line miss',fmt(a.line_mas,1)+' mas')+stat('Circular-path miss',fmt(a.arc_mas,1)+' mas')+stat('Drop one Keck date',fmt(a.min_mas,1)+' – '+fmt(a.max_mas,1)+' mas')+stat('Projected distance · 2023',fmt(a.projected_AU)+' AU')+stat('Baseline from '+data[0].date.slice(0,4),fmt(a.span_yr,2)+' yr')+stat('Projected chord speed',fmt(a.chord_kms)+' km/s')+'<p class=warn>1 mas = 0.001 arcsecond. This sensitivity range omits one date at a time. A projected orbit can change both apparent radius and angular speed. The chord gives net motion across the sky.</p><h3>Atmospheric evidence</h3>'+stat('F430M / F410M',fmt(a.ratio,3)+' ± '+fmt(a.sigma,3))+'<p>Balmer et al. found evidence for carbon dioxide with several filters and atmosphere models. This single flux ratio cannot measure abundance.</p><p><a href="https://arxiv.org/abs/1110.1382">Hubble</a> · <a href="https://arxiv.org/abs/1604.08157">Keck</a> · <a href="https://arxiv.org/abs/2503.13608">Webb</a></p>');
 if(hrChoice===1)return html('hrMain','<img alt="Webb image of HR 8799 and four giant planets" style="max-height:470px" src="'+t.HR+'"><p class=warn><a href="https://esawebb.org/images/weic2504a/">Webb NIRCam</a> · NASA, ESA, CSA, STScI, W. Balmer (JHU), L. Pueyo and M. Perrin (STScI)</p>');
 if(hrChoice===2)return html('hrMain','<img alt="Hubble NICMOS image before and after starlight subtraction" src="'+t.Hubble+'"><p>Find the faint planets in the middle panel. The right panel is a schematic. Hubble recovered b, c and d. Planet e has no Hubble position in this series.</p><a href="https://science.nasa.gov/asset/hubble/hr-8799-exoplanet-system/">NASA, ESA and R. Soummer (STScI) ↗</a>');
 if(hrChoice===3){
  let f=t.flux.filter(r=>r.planet===hrPlanet);
  html('hrMain','<canvas id=orbitPlot width=920 height=540></canvas><p>Webb NIRCam · HR 8799 '+hrPlanet+' · gold marks F430M. The bars show the published flux uncertainties.</p><details><summary>Photometry</summary>'+f.map(r=>stat(r.band,fmt(r.flux_uJy)+' ± '+fmt(r.err_uJy)+' µJy')).join('')+'</details>');
  let {mark}=plotFrame('orbitPlot',1.5,4.9,0,Math.ceil(Math.max(...f.map(r=>r.flux_uJy+r.err_uJy))/40)*40,'Flux density · µJy','Wavelength · µm');
  for(let r of f)mark(r.wavelength_um,r.flux_uJy,r.err_uJy,r.band==='F430M'?'#ffc47a':'#86e7db',8);
  return
 }
 html('hrMain','<canvas id=orbitPlot width=980 height=690 aria-label="Sky offsets from HR 8799"></canvas><p><span class=amber>● Hubble</span>　○ Keck　<span class=teal>● Webb</span>　<span style="color:#c4afff">× Arc estimate</span>　<span style="color:#ff9193">+ Straight estimate</span></p><details><summary>East and north offsets in arcseconds</summary>'+data.map(o=>stat(o.date+' · '+o.telescope,fmt(o.east,4)+'″ / '+fmt(o.north,4)+'″')).join('')+'</details>');
 let g=$('orbitPlot').getContext('2d'),X=x=>575-290*x,Y=y=>340-290*y;
 for(let j=-3;j<=3;j++){g.strokeStyle='#18314a';g.beginPath();g.moveTo(X(j/2),20);g.lineTo(X(j/2),638);g.moveTo(20,Y(j/2));g.lineTo(960,Y(j/2));g.stroke()}
 g.font='23px system-ui';g.fillStyle='#a8bfd5';g.fillText('← E      N ↑',26,111);g.fillText('0.5″',35,649);g.fillRect(35,659,145,3);g.fillStyle='#f5c285';g.fillText('✦ HR 8799',561,347);
 for(let p of 'bcde'){
  let arr=t.motion.filter(d=>d.planet===p),last=arr.at(-1);
  g.globalAlpha=p===hrPlanet?1:.57;g.beginPath();for(let v of arr)g.lineTo(X(v.east),Y(v.north));g.strokeStyle='#728fab';g.lineWidth=2;g.stroke();
  for(let v of arr){g.beginPath();g.arc(X(v.east),Y(v.north),v.telescope==='Keck'?4:9,0,7);g.fillStyle=v.telescope==='Keck'?'#ccd9f1':v.telescope==='Webb'?'#89f0d4':'#ffc47a';g.fill()}
  g.fillText(p,X(last.east)+16,Y(last.north)+7)
 }
 g.globalAlpha=1;
 for(let k of ['arc','line']){
  let x=X(a[k+'_e']),y=Y(a[k+'_n']);g.strokeStyle=k==='arc'?'#c4afff':'#ff9193';g.lineWidth=4;g.save();g.translate(x,y);if(k==='arc')g.rotate(pi/4);g.beginPath();g.moveTo(-12,0);g.lineTo(12,0);g.moveTo(0,-12);g.lineTo(0,12);g.stroke();g.restore()
 }
}
function periodLab(){
 let data=load('history')[cycleID];
 tab('<div class=ey>Roman WFI · F146 · Sep 15 to Dec 8</div><h2>Does the pattern return?</h2><div class=row><select id=whichStar aria-label="Star">'+[20186,11969,13603].map(v=>opt(v,'L'+v+(v===13603?' · OGLE comparison':''))).join('')+'</select><select id=testStage aria-label="Fit sample"><option value="prior">Earlier prediction</option><option value="all">Fit all dates</option><option value="through_november">Reserve December</option></select><select id=multiple aria-label="Trial cycle"><option>Short cycle</option><option>Double cycle</option></select></div><canvas id=periodGraph width=980 height=560></canvas><div id=measureInfo></div><p>Each dot is one exposure. Fold the elapsed time by the trial period so that repeated dips line up. The line shows a Fourier model. Tap a point for its time and flux.</p><button onclick="study(0);$(\'variable\').value=\'L'+cycleID+'\';series()">Open original visits →</button>','');
 $('whichStar').value=cycleID;$('whichStar').onchange=()=>{cycleID=+$('whichStar').value;periodLab()};
 function show(){
  let stage=$('testStage').value,all=stage==='all',dec=stage==='through_november',tests=data.tests.filter(t=>t.stage===stage),t=tests[$('multiple').selectedIndex],r=data.rows,hold=v=>all|| (dec?v[3].startsWith('2026-12'):v[2]===4),pct=x=>fmt(100*x,2)+'%';
  let {x,y,mark,line}=plotFrame('periodGraph',0,1,.55,1.35,'Relative brightness','Phase · cycles');
  line(t.curve.map((v,i)=>[i/200,v]),'#88e9d7',3);
  let pts=[];for(let v of r){let u=(v[0]/t.p%1+1)%1;mark(u,v[1],0,v[2]===4?'#ffc077':'#a3c8f3',hold(v)?5:3);pts.push([x(u),y(v[1]),v])}
  txt('measureInfo','Blue · earlier sample     /     Gold · extended coverage');
  let cv=$('periodGraph');cv.onpointerdown=e=>{let b=cv.getBoundingClientRect(),dist=w=>Math.hypot(w[0]-(e.clientX-b.x)*cv.width/b.width,w[1]-(e.clientY-b.y)*cv.height/b.height),v=pts.sort((a,b)=>dist(a)-dist(b))[0][2];txt('measureInfo',v[3].slice(0,19).replace('T',' ')+' UTC   /   flux '+fmt(v[1],5))};
  html('rhs','<div class=ey>L'+cycleID+' · '+r.length+' accepted exposures</div><h2>'+fmt(t.p,5)+' hours</h2>'+stat('Time span','84.7 days')+stat('Scored exposures',r.filter(hold).length)+stat('Short cycle · RMS',pct(tests[0].r))+stat('Double cycle · RMS',pct(tests[1].r))+stat('Best constant · RMS',pct(t.flat))+'<p>'+(all?'This is an in-sample fit. The scan covers ±3% around each prior trial.':dec?'Only three December points are available. The short time span makes the comparison unstable.':'The trial periods come from earlier November data. The curves use 82 original Nov 29–30 exposures. Only the added measurements in gold count toward these errors.')+'</p><p class=warn>Lower error means closer agreement. The longer model has six harmonics versus three. The two dips could be successive eclipses or other variability. The period and physical source remain uncertain.</p>'+(cycleID===13603?'<p>OGLE-LMC-ECL-48449 lies 0.26″ away. Its catalog orbit is 19.31929 h. The full Roman double cycle is 19.32609 h, a 24.5 s difference. This check illustrates how a single dip interval can hide the orbital period.</p>':'<p>A close catalog association and an independent classification are still missing.</p>'))
 }
 $('testStage').onchange=$('multiple').onchange=show;show()
}
