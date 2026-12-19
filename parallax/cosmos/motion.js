let gaiaRows,gaiaLookup,gaiaFocus='Gaia-ASOI-07947',showGaia=false,moonID=501,moonList,stateVectors,orbitMode='ellipses',crabImages,crabData,orbitData;
const mint='#8fead7',sand='#ffc887',pale='#bcd2ef',coral='#f79b91';
function spinViewer(tracks,target,options){
 let el=$('scene3'),g=el.getContext('2d'),pitch=.74,yaw=-.26,t=options.t,playing=false,last=0,zoom3=1,start,where=[],id=0;
 function view(p){
  let [x,y,z]=p,a=x*cos(yaw)-y*sin(yaw),b=y*cos(yaw)+x*sin(yaw),r=zoom3*301/options.span;
  return [540+a*r,328+(b*sin(pitch)-z*cos(pitch))*r,b*cos(pitch)+z*sin(pitch)]
 }
 function dot(x,y,r,c,glow){
  if(glow){let fog=g.createRadialGradient(x,y,0,x,y,r*4);fog.addColorStop(0,c+'7d');fog.addColorStop(1,c+'00');g.fillStyle=fog;g.fillRect(x-r*4,y-r*4,r*8,r*8)}
  let col=g.createRadialGradient(x-r*.38,y-r*.32,.1,x,y,r*1.2);col.addColorStop(0,'#fcf8de');col.addColorStop(.5,c);col.addColorStop(1,'#141f32');g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,7);g.fill()
 }
 let stars=Array.from({length:285},(_,i)=>[i*941%1080,i*i*73%652,i%7===0?2:1]);
 function draw(){
  where=[];let halo=g.createRadialGradient(540,328,6,540,328,550);halo.addColorStop(0,'#162d45');halo.addColorStop(.55,'#0a1428');halo.addColorStop(1,'#040b16');g.fillStyle=halo;g.fillRect(0,0,1080,656);
  g.fillStyle='#c0dcff66';for(let [x,y,r] of stars)g.fillRect(x,y,r,r);
  for(let track of tracks){
   let sel=track===target;g.strokeStyle=sel?mint:'#8daecd80';g.lineWidth=sel?2.8:1.6;g.beginPath();
   for(let p of track.path){let [x,y]=view(p);g.lineTo(x,y)}g.stroke();
   let pos=track.point(t);where.push([...view(pos),track])
  }
  for(let [x,y,z,item] of [...where,[540,328,0,null]].sort((a,b)=>a[2]-b[2])){
   if(!item){dot(x,y,23,options.tint,true);continue}
   let sel=item===target;dot(x,y,sel?12:8,item.color||pale,sel);if(sel){g.strokeStyle=mint;g.lineWidth=2;g.beginPath();g.arc(x,y,21,0,7);g.stroke()}
   let text=item.name;g.font=(narrow()?'600 30px':'600 23px')+' system-ui';g.fillStyle=sel?mint:'#e2ebfc';g.shadowColor='#020718';g.shadowBlur=7;
   g.fillText(text,Math.max(9,Math.min(x+16,1060-g.measureText(text).width)),Math.max(y-19,26));g.shadowBlur=0
  }
  let length=options.bar*301*zoom3/options.span;
  g.fillStyle=pale;g.font='20px system-ui';g.fillRect(30,613,length,3);g.fillText(fmt(options.bar,2)+' '+options.unit,30,600);
  g.textAlign='right';g.fillText(options.center,1044,620);g.textAlign='left';
  $('scrubber').value=t;options.update(t)
 }
 el.onpointerdown=e=>{start=[e.clientX,e.clientY,yaw,pitch];el.setPointerCapture(e.pointerId)};
 el.onpointermove=e=>{if(start){yaw=start[2]+(e.clientX-start[0])*.009;pitch=clamp(start[3]+(e.clientY-start[1])*.009,-pi/2,pi/2);draw()}};
 el.onpointerup=e=>{if(start&&Math.hypot(e.clientX-start[0],e.clientY-start[1])<6){let b=el.getBoundingClientRect();for(let [x,y,z,item] of where)if(Math.hypot(x-(e.clientX-b.x)*1080/b.width,y-(e.clientY-b.y)*656/b.height)<34){item.select();break}}start=null};
 el.onpointercancel=()=>start=null;
 function play(ts){if(!playing||!el.isConnected||page!==1||document.hidden){playing=false;if(el.isConnected)$('run3').textContent='▶ Play';return}
 if(ts-last>40){t+=Math.min(100,ts-last)*options.rate/1000;if(t>options.max)t=0;last=ts;draw()}id=requestAnimationFrame(play)}
 $('run3').onclick=()=>{playing=!playing;txt('run3',playing?'Ⅱ Pause':'▶ Play');cancelAnimationFrame(id);if(playing){last=performance.now();id=requestAnimationFrame(play)}};
 $('scrubber').max=options.max;$('scrubber').oninput=e=>{t=+e.target.value;draw()};
 $('face3').onclick=()=>{pitch=pi/2;yaw=0;zoom3=1;draw()};
 $('zoom3').onclick=()=>{zoom3=zoom3===1?2:1;draw()};draw()
}
function stage3(){return '<canvas id=scene3 aria-label="Drag to rotate the orbit view" width=1080 height=656></canvas><div class=row><button id=run3>▶ Play</button><input type=range step=any aria-label="Time offset" min=0 id=scrubber><button id=face3>Top view</button><button id=zoom3>1× / 2×</button></div><div class=teal id=stamp3></div>'}
function openMoons(n){moonID=({Earth:301,Mars:401,Jupiter:501,Saturn:606,Uranus:703,Neptune:801,Pluto:901})[n]||501;openField(12)}
function moonLab(){
 moonList??=load('moons');stateVectors??=load('statevec');let v=stateVectors,s=moonList.find(p=>+p.code===moonID),name=s.planet,all=moonList.filter(p=>p.planet===name),q=v.stats.find(a=>a.code===moonID),demo=!q;
 let systems=['Earth','Mars','Jupiter','Saturn','Uranus','Neptune','Pluto'];
 let obs=demo?[s]:all.filter(a=>v.tracks[a.code]);
 tab('<div class=ey>JPL · 460 natural satellites</div><h2>'+name+' and its moons</h2><div class=row><select id=parentMoon aria-label="Select planet">'+systems.map(n=>opt(n,n)).join('')+'</select><select id=pickMoon aria-label="Select satellite">'+all.map(p=>opt(p.code,p.moon+(v.tracks[p.code]?' · Horizons':''))).join('')+'</select></div>'+stage3()+'<p class=warn>Drag to turn the view. Dot sizes are illustrative. '+(demo?'Single orbit in its own reference plane, from mean elements at the listed epoch. Precession and perturbations are omitted.':'JPL Horizons, relative to the planet in J2000 ecliptic axes. Four-hour samples from January through April 2026. Paths show one revolution from the start. Cubic interpolation uses position and velocity.')+'</p><div id=lap></div>',
 '<div class=ey>'+s.ephem+' · '+s.frame+' plane</div><h2>'+s.moon+'</h2>'+stat('Orbital size',fmt(s.a_km,0)+' km')+stat('One-way light time at a',fmt(s.delay_s,3)+' s')+stat('Mean table period',fmt(s.days,6)+' d')+(q?stat('Period from motion',fmt(q.arc_period_d,6)+' d')+stat('Mean orbital speed',fmt(q.speed_km_s,2)+' km/s'):'')+stat('Inclination',fmt(s.inc_deg,2)+'°')+stat('Eccentricity',fmt(s.ecc,4))+stat('Element epoch',s.epoch+' TDB')+stat('Mean radius',s.radius_km&&s.radius_km!=='n/a'?s.radius_km+' km':'—')+stat('Surface gravity',s.surface_mps2?fmt(s.surface_mps2,4)+' m/s²':'—')+stat('Escape speed',s.escape_kms?fmt(s.escape_kms,3)+' km/s':'—')+(s.species?'<h3>'+s.species+'</h3><p>'+s.evidence+'</p><a href="'+s.url+'">NASA observations ↗</a>':'')+'<p class=warn>Motion periods use 120 days of angular change. They can differ from published mean elements. Gravity assumes a sphere.</p><a href="https://ssd.jpl.nasa.gov/sats/elem/">JPL mean elements ↗</a><div id=step3></div>');
 if(s.radius_km>0&&name!=='Pluto')$('rhs').insertAdjacentHTML('afterbegin','<button class=on id=shadowLink>Compare with the Sun ↗</button>');
 if($('shadowLink'))$('shadowLink').onclick=()=>shadow12('moon',s.moon);
 $('parentMoon').value=name;$('parentMoon').onchange=e=>openMoons(e.target.value);$('pickMoon').value=moonID;
 function select(k){moonID=+k;moonLab()}
 $('pickMoon').onchange=e=>select(e.target.value);
 function position(p,t){
  if(demo){
   let m=p.mean_deg*rad+t*2*pi/p.days,E=m;for(let j=0;j<16;j++)E-=(E-p.ecc*sin(E)-m)/(1-p.ecc*cos(E));
   let a=p.a_km*(cos(E)-p.ecc),b=p.a_km*Math.sqrt(1-p.ecc*p.ecc)*sin(E),w=p.arg_deg*rad,n=p.node_deg*rad,x=a*cos(w)-b*sin(w),y=a*sin(w)+b*cos(w),h=y*cos(p.inc_deg*rad);return [x*cos(n)-h*sin(n),x*sin(n)+h*cos(n),y*sin(p.inc_deg*rad)]
  }
  let u=clamp(t*6,0,720),j=Math.min(719,Math.floor(u)),f=u-j,A=v.tracks[p.code][j],B=v.tracks[p.code][j+1];
  return A.slice(0,3).map((a,k)=>a*(1+2*f)*(1-f)**2+B[k]*f*f*(3-2*f)+14400*f*(1-f)*((1-f)*A[k+3]-f*B[k+3]))
 }
 let tracks=obs.map((p,j)=>{let days=demo?p.days:v.stats.find(q=>q.code===+p.code).arc_period_d;return {name:p.moon,code:p.code,point:t=>position(p,t),select:()=>select(p.code),path:Array.from({length:181},(_,i)=>position(p,days*i/180)),color:[sand,pale,mint,coral][j%4]}});
 let target=tracks.find(t=>+t.code===moonID),span=Math.max(...obs.map(p=>p.a_km*(1+p.ecc))),bar=10**Math.floor(Math.log10(span*.55));
 if(!demo&&name==='Jupiter')html('lap','<h3>Three moons keep time</h3><p>Io, Europa and Ganymede move close to a 4 : 2 : 1 rhythm. Their combined longitude stays near half a turn. This angle uses instantaneous ecliptic positions.</p><div id=lock></div><p>Using orbital size and period for each of the four large moons gives a median estimate of Jupiter’s gravitational parameter within 0.04% of JPL’s value. Both inputs draw on related models.</p>');
 spinViewer(tracks,target,{t:0,span,bar,unit:'km',center:name,tint:name==='Saturn'?'#efca86':name==='Jupiter'?'#e7a87a':'#7dbbe7',max:demo?s.days:120,rate:Math.min(3,(q?.arc_period_d||s.days)/7),update:t=>{
  txt('stamp3',demo?'Epoch + '+fmt(t,4)+' days':new Date(Date.UTC(2026,0,1)+t*86400000).toISOString().slice(0,16).replace('T',' ')+' TDB');
  let distance=Math.hypot(...target.point(t));html('step3','<h3>At selected time</h3>'+stat('Center distance',fmt(distance,0)+' km')+stat('Light time',fmt(distance/299792.458,3)+' s')+tidalPanel(moonID,distance));
  if($('lock')){let a=tracks.slice(0,3).map(w=>w.point(t)).map(p=>Math.atan2(p[1],p[0])/rad);html('lock',stat('Io − 3 Europa + 2 Ganymede',fmt(((a[0]-3*a[1]+2*a[2])%360+360)%360,2)+'°'))}
 }})
}
function getGaia(){
 if(!gaiaRows){let d=load('g4');gaiaRows=d.data.map(row=>Object.fromEntries(d.columns.map((k,i)=>[k,row[i]])));gaiaLookup=new Map(gaiaRows.map(r=>[r.name,r]))}
 return gaiaRows
}
function openGaia(id){gaiaFocus=id;openField(13)}
function mapGaia(){go(0);scale(2,2);let i=points.findIndex(q=>q.name===gaiaFocus);if(i>=0)choose(i,true);if(narrow())$('right').classList.add('open')}
function gaiaLab(){
 let rows=getGaia(),r=gaiaLookup.get(gaiaFocus),host=r.archive_host||r.local||r.known_system||r.name;
 tab('<div class=ey>Gaia DR4 · December 2026</div><h2>Search 9,595 entries</h2><div class=row><input id=gsearch aria-label="Gaia candidate, system or source" placeholder="Name, candidate or source ID"><select id=gkind aria-label="Gaia selection"><option>All entries</option><option>Nearby catalog</option><option>NASA host match</option><option>Gaia confirmation ID</option><option>Missing distance</option></select></div><div class=row><button onclick="openGaia(&quot;Gaia-ASOI-07947&quot;)">HR 8799</button><button onclick="openGaia(&quot;Gaia-ASOI-08077&quot;)">GJ 65 A</button><button onclick="openGaia(&quot;Gaia-ASOI-07932&quot;)">van Maanen 2</button></div><div id=gcount></div><div id=glist></div><div class=row><button id=gback>← Previous</button><button id=gmore>Next →</button></div><p class=warn>7,812 entries have distances in the map, representing 7,801 source IDs. Rows with multiple solutions remain linked. A match to a cataloged star does not identify the same planet.</p>','');
 let pageNo=0;
 function list(){
  let term=$('gsearch').value.toLowerCase().replace(/[ -]/g,''),mode=$('gkind').selectedIndex;
  let results=rows.filter(q=>[true,q.cns,q.archive_host,q.gaia_confirmed_id,!q.d][mode]&&(!term||[q.name,q.source_id,q.archive_host,q.local,q.known_system,q.gaia_confirmed_id].join(' ').toLowerCase().replace(/[ -]/g,'').includes(term)));
  if(!term&&mode===0){let i=results.indexOf(r);if(i>=0)results.unshift(...results.splice(i,1))}
  let from=pageNo*7;txt('gcount',results.length?fmt(from+1)+'–'+fmt(Math.min(from+7,results.length))+' of '+fmt(results.length):'No matches. Try a shorter name or ID.');
  $('gmore').disabled=from+7>=results.length;$('gback').disabled=!pageNo;
  let part=results.slice(from,from+7);html('glist',part.map(q=>'<button class="grow '+(q===r?'on':'')+'"><span>'+(q.archive_host||q.local||q.known_system||q.name)+'<small>'+(q.archive_host||q.local||q.known_system?q.name:q.solution_type)+'</small></span><span>'+(q.d?fmt(q.d*1000,2)+' pc':'—')+'</span></button>').join(''));
  [...$('glist').children].forEach((b,i)=>b.onclick=()=>{r=part[i];gaiaFocus=r.name;info();list();if(narrow())$('rhs').scrollIntoView()})
 }
 function info(){
  let special=r.name.endsWith('07947')&&r.name.includes('ASOI')?'<h3>Two scales in one system</h3><p>The Gaia signal has a 471-day period. The possible Webb source is much farther away in projection.</p><button onclick="openField(14)">Test the geometry →</button>':r.cns==='424'?'<p class=amber>Low significance. An alternative fit to the GJ 65 binary did not support a robust inner companion.</p>':r.cns==='240'?'<p class=amber>A white dwarf with a candidate signal. Companion mass depends on the model and the contribution of light from a companion.</p>':'';
  html('rhs','<div class=ey>'+r.name+'</div><h2>'+(r.archive_host||r.local||r.known_system||'Gaia source')+'</h2>'+stat('Gaia DR4 source',r.source_id)+stat('Gaia confirmation ID',r.gaia_confirmed_id||'None listed')+stat('Distance estimate',r.d?fmt(r.d*1000,3)+' pc':'—')+stat('RA · Dec',r.ra!=null?fmt(r.ra,5)+'° / '+fmt(r.dec,5)+'°':'—')+stat('Orbit matches',r.n_sol||'—')+stat('Period',r.period?fmt(r.period,4)+(r.period_error!=null?' ± '+fmt(r.period_error,4):'')+' d':'—')+stat('Eccentricity',fmt(r.eccentricity,3))+stat('Inclination',r.inclination!=null?fmt(r.inclination,2)+'°':'—')+stat('Photocenter orbit',r.semi_major_axis?fmt(r.semi_major_axis,4)+' mas':'—')+'<p style="overflow-wrap:anywhere">'+r.solution_type+'</p><div class=row>'+(r.d?'<button id=mapG>Locate in 3D</button>':'')+(r.archive_host?'<button id=archiveG>NASA planets</button>':'')+(r.cns?'<button id=cnsG>Nearby star</button>':'')+'</div>'+special+'<p class=warn>Candidate catalog. Multiple fits can describe the same signal. A missing orbit means no matching period was selected from the three orbital tables. A photocenter tracks the center of light.</p><a href="https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf">Gaia methods and caveats ↗</a>');
  if($('mapG'))$('mapG').onclick=mapGaia;if($('archiveG'))$('archiveG').onclick=()=>openPlanets(r.archive_host);
  if($('cnsG'))$('cnsG').onclick=()=>{go(0);scale(1);choose(points.findIndex(a=>a.id===r.cns),true);if(narrow())$('right').classList.add('open')}
 }
 $('gback').onclick=()=>{pageNo--;list()};$('gmore').onclick=()=>{pageNo++;list()};$('gkind').onchange=$('gsearch').oninput=()=>{pageNo=0;list()};info();list()
}
function gravityLab(){
 orbitData??=load('orbits');let a=orbitData,fit=a[orbitMode],v=fit.v,ps='bcde',ix=ps.indexOf(hrPlanet),scores=a.scores.filter(q=>q.model===orbitMode&&q.planet===hrPlanet),s=scores[0],span=fit.span[ix];
 function xyz(j,t){
  let [inc,node]=v,A=v[2+j],L=v[6+j]-2*pi*t*Math.sqrt(1.5/A**3),h=v[10+j]||0,k=v[14+j]||0,F=L;
  for(let i=0;i<6;i++)F-=(F-k*sin(F)+h*cos(F)-L)/(1-k*cos(F)-h*sin(F));
  let b=1/(1+Math.sqrt(1-h*h-k*k)),x=A*((1-b*h*h)*cos(F)+b*h*k*sin(F)-k),y=A*((1-b*k*k)*sin(F)+b*h*k*cos(F)-h),u=y*cos(inc);
  return [-x*cos(node)+u*sin(node),-x*sin(node)-u*cos(node),y*sin(inc)]
 }
 let tracks=[...ps].map((p,j)=>({name:p,select:()=>{hrPlanet=p;gravityLab()},point:t=>xyz(j,t-12),path:Array.from({length:161},(_,k)=>xyz(j,k/160*Math.sqrt(v[2+j]**3/1.5))),color:[sand,mint,coral,pale][j]}));
 tab('<div class=ey>HR 8799 · Newtonian two-body models</div><h2>Four planets in a shared plane</h2><div class=row><select id=modelHR aria-label="Orbit model">'+opt('circle','Circular · Keck')+opt('ellipses','Elliptical · Keck')+opt('early','Elliptical · Hubble + Keck')+'</select>'+[...ps].map(p=>'<button class="'+(p===hrPlanet?'on':'')+'" onclick="hrPlanet=this.textContent;gravityLab()">'+p+'</button>').join('')+'</div>'+stage3()+'<p class=warn>Drag to rotate. Top view faces the sky plane with north up and east left. The fit assumes 1.5 solar masses, 41.2441 pc and independent orbits. Depth has a mirror ambiguity. Playback shows model positions only.</p><button onclick="openField(10)">Compare telescope images →</button>',
 '<div class=ey>HR 8799 '+hrPlanet+' · '+fit.n+' positions across four planets</div><h2>Predicting Webb’s view</h2>'+stat('Fitted orbit size',fmt(v[ix+2])+' AU')+stat('Eccentricity',fmt(Math.hypot(v[ix+10]||0,v[ix+14]||0),3))+stat('Plane tilt',fmt(v[0]/rad,1)+'°')+stat('Period',fmt(Math.sqrt(v[2+ix]**3/1.5),1)+' years')+'<h3>Prediction error</h3>'+stat('Earlier sky circle',[21.3,6.6,99.6,76.1][ix]+' mas')+scores.map(q=>stat(({Webb:'Webb NIRCam',NIRISS:'Webb NIRISS',GRAVITY:'VLTI GRAVITY'})[q.telescope],fmt(q.miss_mas,1)+' mas')).join('')+stat('NIRCam · omit one date',fmt(span[0],1)+' – '+fmt(span[1],1)+' mas')+'<p class=warn>Tests use observations from 2018 and 2023 excluded from fitting. An angular error of 1 mas corresponds to about 0.041 AU at the adopted distance. Sensitivity ranges are not confidence intervals.</p><div id=innerG></div>');
 $('modelHR').value=orbitMode;$('modelHR').onchange=e=>{orbitMode=e.target.value;gravityLab()};
 html('innerG','<h3>Could both inner signals be one body?</h3><p>Test the 471-day Gaia candidate against Webb’s reported projected offset of about 150 mas. Change the assumed system mass.</p><input id=starMass aria-label="Assumed total solar masses" type=range min=1.30 max=1.70 step=.01 value=1.50><div id=bound></div><p class=warn>Even the outer limit approaches only twice the semimajor axis. The central values are incompatible for one bound orbit under these assumptions. Either candidate could be spurious. Gaia also fits acceleration.</p><button onclick="openGaia(&quot;Gaia-ASOI-07947&quot;)">Gaia entry</button> <a href="https://arxiv.org/abs/2609.10507">NIRISS study ↗</a>');
 $('starMass').oninput=()=>{let m=+$('starMass').value,b=(m*(471.007214/365.25)**2)**(1/3);html('bound',stat('Total mass',fmt(m,2)+' M☉')+stat('Semimajor axis',fmt(b,3)+' AU')+stat('Bound orbit ceiling','< '+fmt(2*b*24.451975,1)+' mas')+stat('Webb candidate','149.8 mas · 6.12 AU'))};$('starMass').oninput();
 spinViewer(tracks,tracks[ix],{t:25.843,span:77,bar:20,unit:'AU',center:'HR 8799',tint:'#f9deaf',max:42,rate:2.2,update:t=>{let p=tracks[ix].point(t);txt('stamp3','Year ≈ '+(1998+t).toFixed(2)+'   ·   '+hrPlanet+'   ·   projected separation '+fmt(Math.hypot(p[0],p[1]))+' AU')}})
}
function crabLab(){
 crabData??=load('crab');let d=crabData,f=d.fits[0],pts=d.points,cur=pts.findIndex(r=>r[0]===2535&&r[1]===2735),zoomed=false;
 if(cur<0)cur=120;
 tab('<div class=ey>Hubble · WFPC2 and WFC3 · M1</div><h2>The Crab in motion</h2><div class=row><button id=oldC>1999 mosaic</button><button id=newC>2024 mosaic</button><button id=vectorC>Vectors</button><button id=closeC>Inspect 3×</button></div><canvas id=crabSky width=1040 height=1040 aria-label="Drag the date divider or tap a filament to inspect it"></canvas><input aria-label="Image comparison position" id=wipeC type=range min=0 max=100 value=50 style="width:100%"><p class=warn>Drag the divider. Tap a filament to inspect the closest measured patch. Vectors show the actual displacement at the image scale. Newer data are on the right. Dark corners mark missing coverage.</p><small><a href="https://science.nasa.gov/asset/hubble/crab-nebula-1999/">WFPC2</a> · <a href="https://science.nasa.gov/asset/hubble/crab-nebula-2024/">WFC3</a> · NASA, ESA, STScI, William Blair (JHU). Processing by Joseph DePasquale (STScI).</small>',
 '<div class=ey>Two patch sizes · same images</div><h2>'+fmt(f.fraction*100,3)+'% radial expansion</h2>'+stat('Matched point references',d.stars)+stat('Median registration residual',fmt(d.referr,2)+' px')+stat('105 px patches',f.used+' · '+fmt(f.fraction*100,3)+'%')+stat('145 px patches',d.fits[1].used+' · '+fmt(d.fits[1].fraction*100,3)+'%')+'<p>Each patch was matched in both directions. A common expansion fits most filaments. This measures shifting patterns in processed images.</p><canvas id=pairC width=720 height=348></canvas><div id=inspectC></div><h3>How much time elapsed?</h3><input type=range aria-label="Assumed years between observations" min=22.1 max=24.5 value=24 step=.1 id=intervalC><div id=timeC></div><p class=warn>The older mosaic spans October 1999 to January 2002. Backward extrapolation assumes constant speed. The historical supernova was seen in 1054. Acceleration and mixed exposure dates limit this estimate.</p><button onclick="level(2,&quot;Crab Nebula&quot;)">Locate in Milky Way</button> <a href="https://arxiv.org/abs/2502.19632">Proper-motion study ↗</a>');
 let cv=$('crabSky'),g=cv.getContext('2d'),side=1040,drawVectors=false,scale0=1040/3864,origin=[0,0],dragging=false,ref=[...f.center];
 function info(){
  let [x,y,u,v,cc,dr]=pts[cur],dt=+$('intervalC').value;
  html('inspectC',stat('Old / new','Left / right')+stat('Pixel center · early frame',x+' , '+y)+stat('Right · down',u+' , '+v+' px')+stat('Match correlation',fmt(cc,3))+stat('Radial movement',fmt(dr,2)+'″'));
  html('timeC',stat('Elapsed time',fmt(dt,1)+' years')+stat('Projected pattern speed',fmt(4.74047*(6500/3.26156)*dr/dt,0)+' km/s')+stat('Linear convergence year','≈ '+Math.round(2024.2-dt-dt/f.fraction)+' CE'))
 }
 function draw(){
  if(!cv.isConnected||!crabImages.every(i=>i.naturalWidth))return;
  let wipe=+$('wipeC').value*10.4,s=scale0*(zoomed?3:1),off=ref.map(a=>zoomed?clamp(a-520/s,0,3864-1040/s):0);origin=off;
  function paint(ctx,X,Y,R,ox,oy,k){
   let M=d.affine,A=M[0],B=M[1],det=A[0]*B[1]-B[0]*A[1];
   ctx.save();ctx.beginPath();ctx.rect(X,Y,R,R);ctx.clip();ctx.translate(X-ox*R,Y-oy*R);let a=R/3864;
   ctx.scale(a,a);if(k){ctx.transform(B[1]/det,-B[0]/det,-A[1]/det,A[0]/det,0,0);ctx.translate(-A[2],-B[2])}ctx.drawImage(crabImages[k],0,0,3864,3864);ctx.restore()
  }
  g.fillStyle='#020712';g.fillRect(0,0,1040,1040);
  for(let k of [0,1]){g.save();g.beginPath();g.rect(k?wipe:0,0,k?1040-wipe:wipe,1040);g.clip();paint(g,0,0,3864*s,off[0]/3864,off[1]/3864,k);g.restore()}
  if(drawVectors){g.strokeStyle='#a5fff2cf';g.lineWidth=2;g.beginPath();for(let [x,y,u,v] of pts){g.moveTo((x-off[0])*s,(y-off[1])*s);g.lineTo((x+u-off[0])*s,(y+v-off[1])*s)}g.stroke();g.fillStyle=mint;for(let [x,y,u,v] of pts)g.fillRect((x+u-off[0])*s-2,(y+v-off[1])*s-2,4,4)}
  let [x,y,u,v]=pts[cur];g.strokeStyle=sand;g.lineWidth=3;g.strokeRect((x-off[0]-52)*s,(y-off[1]-52)*s,105*s,105*s);g.fillStyle='#fff7e8';g.fillRect(wipe-1.5,0,3,1040);
  let h=$('pairC').getContext('2d');h.fillStyle='#050917';h.fillRect(0,0,720,348);
  for(let k of [0,1]){let ratio=348/240;h.save();h.beginPath();h.rect(k*372,0,348,348);h.clip();paint(h,k*372,0,3864*ratio,(x-120)/3864,(y-120)/3864,k);h.strokeStyle=sand;h.lineWidth=2;h.strokeRect(k*372+174+(k*u-52)*ratio,174+(k*v-52)*ratio,105*ratio,105*ratio);h.restore()}
  info()
 }
 $('oldC').onclick=()=>{$('wipeC').value=100;draw()};$('newC').onclick=()=>{$('wipeC').value=0;draw()};$('intervalC').oninput=info;$('wipeC').oninput=draw;
 $('vectorC').onclick=()=>{$('vectorC').classList.toggle('on',drawVectors=!drawVectors);draw()};
 $('closeC').onclick=()=>{$('closeC').classList.toggle('on',zoomed=!zoomed);ref=pts[cur].slice(0,2);draw()};
 function pointer(e,down){
  let b=cv.getBoundingClientRect(),x=(e.clientX-b.left)/b.width,y=(e.clientY-b.top)/b.height;
  if(down){dragging=Math.abs(100*x-$('wipeC').value)<4;if(dragging)cv.setPointerCapture(e.pointerId)}
  if(dragging){$('wipeC').value=x*100;draw()}
  else if(down){let dist=Infinity;pts.forEach(([a,b],i)=>{let r=Math.hypot(a-origin[0]-x*3864/(zoomed?3:1),b-origin[1]-y*3864/(zoomed?3:1));if(r<dist){dist=r;cur=i}});draw()}
 }
 cv.onpointerdown=e=>pointer(e,true);cv.onpointermove=e=>{if(dragging)pointer(e,false)};cv.onpointerup=cv.onpointercancel=()=>dragging=false;
 crabImages??=['1999','2024'].map(y=>{let img=new Image();img.src=load('plate'+y);return img});
 for(let img of crabImages)img.onload=draw;draw()
}
