let diskCache16,passCache16,exCache16,tourCache16,band16='f300m',slot16=6,wide16=0,flight16=0,year16=0,route16=14;
const menu16=()=>'<div class="row sky13">'+[64,114,115,116,117,118,119,108,109,110,111,112,113,102,103,104,105,106,107,95,94,96,97,98,99,100,101,91,88,89,90,92,93,82,83,84,85,86,87,76,77,78,79,80,81].map(i=>button14(labs[i],'openField('+i+')',lab===i)).join('')+'</div>';
function diskScope16(){
 if(!diskCache16){let u=load('disk16');diskCache16={img:u.img,r:rowObjects(u.radial),d:rowObjects(u.dips)}}
 let {img,r,d}=diskCache16,filters=Object.keys(img),name=band16.toUpperCase();
 let filterList=ks=>ks.map(k=>button14(k.toUpperCase(),"band16='"+k+"';diskScope16()",k===band16)).join('');
 tab(menu16()+`<div class=ey>Orion · 114–426 · 390 pc assumed</div><h2>A planet-forming disk in silhouette</h2>
 <div class=row><small>Roman</small>${filterList(filters.filter(k=>k.length===4))}</div>
 <div class=row><small>Webb</small>${filterList(filters.filter(k=>k.length===5))}</div>
 ${scopeCanvas('diskPlate16',760,760)}
 <p>5″ field · north up, east left. Each band has its own contrast. Blue patches mark missing pixels. Roman observed before final focus in October 2026. Webb observed in September–October 2022.</p>
 <p>The gold bar shows the diameter of Neptune’s orbit at this scale. The disk’s published 2.7″ span is about 1,053 AU, roughly 17.5 of those diameters.</p><button onclick="level(0,'Neptune')">Visit Neptune ↗</button> <button onclick="custom13={family:'disc',name:'Orion 114–426',ra:83.79719,dec:-5.40732,pc:390,origin:57};openField(42)">One sky ↗</button>`,
 `<div class=ey>Webb · absorption at 3 μm</div><h2 id=radLabel16></h2>
 <input aria-label="Projected radius" id=rad16 type=range min=0 max=14 step=1 style="width:100%" value="${slot16}"><div class=row>${button14('Narrow strip','wide16=0;diskScope16()',!wide16)}${button14('Wide strip','wide16=1;diskScope16()',!!wide16)}</div>
 <p>Move both windows along the dark lane. The chart always uses Webb F277W, F300M and F335M. Switching the image changes the view behind the windows.</p>
 <div id=diskRead16></div>${scopeCanvas('dip16',700,360)}
 <p>Each point measures a patch against the nebula on either side. The dip is the fraction below a line joining the outer filters. A larger dip can reflect dust, scattering and background structure as well as ice.</p>
 <h3>What persists?</h3><p>At 0.73–0.94″, both ends show a dip in all 42 tests per end. Changing the sampled radius can reverse which side looks deeper. The innermost windows also pick up scattered light.</p>
 <p>Roman resolves the two bright lobes in F213. Its filters stop short of the 3 μm feature. Its F146 center was masked. The dates and filters cannot establish motion here.</p><p><a href="https://arxiv.org/abs/2412.04356">Published ice analysis ↗</a> · <a href="https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets">Roman data ↗</a></p>`);
 let star=new Image(),plate=tenPlot('diskPlate16'),plot=tenPlot('dip16');
 function paint(){if(!plate.cv.isConnected)return;
  let radius=.55+.05*slot16,rows=r.filter(x=>Math.abs(x.radius-radius)<.001&&x.width===(wide16?.19:.09));
  let {g,say,line}=plate;
  g.fillStyle='#030918';g.fillRect(0,0,760,760);if(star.naturalWidth)g.drawImage(star,0,0,760,760);
  g.fillStyle='#040b18b8';g.fillRect(0,0,760,63);g.fillRect(0,692,760,68);say(name+'   /   '+(band16.length===4?'Roman WFI':'JWST NIRCam'),22,42,'#ffffff',26);
  let s=760/5.05;line(28,727,28+s*60.14/390,727,amber15,6);say('60 AU',73,737,amber15,25);line(550,727,550+s,727,'#ffffff',3);say('1″',711,737,'#ffffff',24);
  let z=plot;z.g.fillStyle='#060d1b';z.g.fillRect(0,0,700,360);
  for(let v of [0,.5,1,1.5]){let y=287-155*v;z.line(73,y,655,y);z.say(v.toFixed(1),12,y+8,cool15,22)}
  let X=[136,330,593],Y=v=>clamp(287-v*155,22,300);['F277W','F300M','F335M'].forEach((v,i)=>z.say(v,X[i]-42,338,cool15,24));
  let stats='';
  for(let [i,v] of rows.entries()){
   let c=i?amber15:aqua15,label=i?'SW':'NE',a=27.5*rad,dx=382+v.side*s*radius*sin(a),dy=382+v.side*s*radius*cos(a);
   g.save();g.translate(dx,dy);g.rotate(-a);g.strokeStyle='#071327';g.lineWidth=7;let w=s*v.width,h=s*.076;g.strokeRect(-w,-h,2*w,2*h);g.strokeStyle=c;g.lineWidth=3;g.strokeRect(-w,-h,2*w,2*h);g.restore();
   let x=dx+v.side*126;line(dx+v.side*36,dy,x,dy,c,2);g.fillStyle='#041122d4';g.fillRect(x-32,dy-20,64,41);say(label,x-18,dy+9,c,25);
   stats+=stat('<span style="color:'+c+'">'+label+' dip</span>',fmt(v.dip*100,1)+'%');
   let values=[v.f277w,v.f300m,v.f335m].map(Y);z.g.setLineDash([7,7]);z.line(X[0],values[0],X[2],values[2],c,1.6);z.g.setLineDash([]);
   values.forEach((y,k)=>{if(k)z.line(X[k-1],values[k-1],X[k],y,c,3);z.dot(X[k],y,c,7)})
  }
  txt('radLabel16',fmt(radius,2)+'″ · '+Math.round(390*radius)+' AU');html('diskRead16',stats+'<small>Intensity / local background</small>')
 }
 star.onload=paint;star.src=img[band16];$('rad16').oninput=e=>{slot16=+e.target.value;paint()};paint()
}
function exposures16(){
 if(!exCache16){let u=load('exposures16');for(let k of ['frames','counts','tests','early'])u[k]=rowObjects(u[k]);exCache16=u}
 let u=exCache16,b=mark15+1,a=u.early[mark15],v=u.counts.filter(o=>o.rank===b);
 let tile=(key,lab)=>`<h3>${lab}</h3><div class=grid16>${u.frames.map((r,i)=>r.band===key?clip15(u.images[mark15][i],(r.visit===38?'21':'30')+' May · '+r.seconds+' s'):'').join('')}</div>`;
 let show=k=>{let r=u.tests.find(o=>o.rank===b&&o.band===k);return stat(k.toUpperCase()+' · all four',fmt(r.ratio,3)+'×')+stat('Range of pairings',fmt(r.low,3)+'–'+fmt(r.high,3)+'×')+stat('Controls',r.n)};
 tab(menu16()+`<div class=ey>Hubble · ACS/WFC · NGC 300</div><h2>Do individual exposures agree?</h2>
 <div class=row><select id=rank16 aria-label="Brightness change rank"></select><button onclick="openField(54)">Combined images ↗</button></div>
 ${tile('f606w','F606W')+tile('f814w','F814W')}
 <p>One arcsecond each. The first two frames in each filter are May 21, 2026. The last two are May 30. North is up and east is left. Each filter has a fixed display stretch across exposures for this position.</p>
 <h3>Earlier red light</h3>${stat('July 2012 · F814W',fmt(a.red_2012,3)+' μJy')+stat('July 2014 / 2012',fmt(a.red_first_vs12,3)+'×')+stat('May 21 / 2012',fmt(a.red_may21_vs12,3)+'×')+stat('May 30 / 2012',fmt(a.red_may30_vs12,3)+'×')}
 <p>The 2012 image adds a fourth date. We could not reliably align or use the 2021 and 2025 cutouts for the leading candidate.</p>`,
 `<div class=ey>Local rank ${b} · detector measurements</div><h2>${fmt(a.ra,6)}°, ${fmt(a.dec,6)}°</h2>
 ${show('f606w')+show('f814w')}<p>Ratios compare May 30 with May 21. Each exposure is normalized to its field controls. The range uses all four cross-date pairings, including flagged measurements.</p>
 <h3>Inside each aperture</h3><div class=table16><small>Exposure</small><small>μJy</small><small>DQ</small><small>Clear</small>${v.map(q=>'<span>'+q.id+'</span><span>'+fmt(q.flux,3)+'</span><span style="color:'+(q.ok?cool15:amber15)+'">'+q.flags+'</span><span>'+fmt(100*q.clean,1)+'%</span>').join('')}</div>
 <p>DQ combines detector flags. Clear is the fraction of the aperture with zero flags. The control selection permits bits 16 and 64. Gold values fail that selection. Flux includes all pixels to expose possible contamination.</p>
 ${b===1?'<p>Both unflagged F606W apertures alone show a rise of about 55% in measured flux. The final red frame has a stronger flag. Omitting it still gives about a 21% normalized increase. A period and an identity remain open.</p><button onclick="colorIndex15=479;openField(53)">Roman #479 ↗</button>':''}
 <p><a href="https://www.stsci.edu/hst/instrumentation/acs/data-analysis/dq-flag-definitions">ACS detector flags ↗</a></p>`);
 chooser14('rank16',u.images.map((v,i)=>[i,'Rank '+(i+1)]),mark15,n=>{mark15=+n;exposures16()})
}
function orbitDrag16(cv,draw,select){
 let a=.29,b=cv.id==='grav19'?1.41:['pair20','io20','sats21','vis21'].includes(cv.id)?1.15:.45,h,req;
 function redraw(){req=0;let A=cos(a),B=sin(a),C=cos(b),D=sin(b);draw(([x,y,z])=>[x*A-y*B,(y*A+x*B)*D+z*C,(y*A+x*B)*C-z*D])}
 cv.style.touchAction='none';cv.onpointerdown=e=>{h=[e.clientX,e.clientY,a,b];cv.setPointerCapture(e.pointerId)};
 cv.onpointermove=e=>{if(h){a=h[2]+(e.clientX-h[0])*.009;b=clamp(h[3]+(e.clientY-h[1])*.009,-1.55,1.55);if(!req)req=requestAnimationFrame(redraw)}};
 cv.onpointerup=e=>{if(h&&select&&Math.hypot(e.clientX-h[0],e.clientY-h[1])<5){let r=cv.getBoundingClientRect();select((e.clientX-r.left)*cv.width/r.width,(e.clientY-r.top)*cv.height/r.height)}h=null};cv.onpointercancel=()=>h=null;redraw();return redraw
}
function passData16(){
 if(!passCache16){let a=load('pass16');passCache16={f:rowObjects(a.fly),e:rowObjects(a.test),s:new Map(rowObjects(a.stars).map(v=>[v.id,v]))}}
 return passCache16
}
function selectPair16(id){flight16=passData16().f.findIndex(v=>v.a===id||v.b===id);if(flight16<0)flight16=0;year16=0;openField(58)}
function tracks16(close=false){
 let {f,s,e}=passData16(),t=f[flight16],a=s.get(t.a),b=s.get(t.b),r=e.find(q=>q.a===t.a&&q.b===t.b);
 let center=close?t.years:0,span=close?Math.max(10,2*t.au/206264.806/t.speed/1.022712165e-6):100000;if(close)year16=t.years;
 let title=x=>x.id===4259?'Ross 867':x.host||x.name,title2=p=>title(s.get(p.a))+' × '+title(s.get(p.b)),name=title2(t);
 let show=(x,i)=>'<h3>'+title(x)+'</h3>'+stat('Distance',fmt(x.d,3)+' pc')+stat('Gaia radial speed',fmt(x.radial_velocity,2)+' ± '+fmt(x.radial_velocity_error,2)+' km/s')+button14('Nearby stars ↗','level(1,passData16().s.get('+x.id+').name)')+(x.host?button14('Planet system ↗','openPlanets(passData16().s.get('+x.id+').host)'):'');
 tab(menu16()+`<div class=ey>Nearby stars · Galactic coordinates</div><h2>${name}</h2>
 <div class=row><select id=pair16 aria-label="Stellar encounter"></select></div>
 <div class=row>${button14('Epsilon Indi A','selectPair16(5449)')+button14('GJ 4276','selectPair16(5537)')+button14('Ross 867','selectPair16(4544)')}</div>
 ${scopeCanvas('passView16',940,732)}
 <input type=range id=year16 aria-label="Years relative to 2016" min="${center-span}" max="${center+span}" step="any" value="${year16}" style="width:100%">
 <div class=row><button onclick="openField(62)">Gravity test</button><button id=now16>2016</button><button id=closest16 class=on>Closest pass</button>${button14(close?'Full tracks':'Magnify pass','tracks16('+(!close)+')')}</div>
 <p>Drag to rotate. ${close?'Magnified to ±'+fmt(span,0)+' years around the modeled pass.':'Each track spans 100,000 years either side of 2016.'} Dots show equal times. The dashed connector joins the closest points. The viewing scale fits both visible tracks. A small gap may look like contact.</p>
 ${show(a,0)+show(b,1)}`,
 `<div class=ey>Straight-line screening model</div><h2>${fmt(t.au,0)} AU</h2>
 ${stat('Closest approach',fmt(Math.abs(t.years),0)+' yr '+(t.years>0?'after':'before')+' 2016')+stat('Relative speed',fmt(t.speed,2)+' km/s')+stat('Starting distance apart',fmt(t.now,3)+' pc')+stat('Radial speed trials',fmt(t.low*206264.8,0)+'–'+fmt(t.high*206264.8,0)+' AU')}
 <p>The first estimate combines CNS5 positions and proper motions with Gaia DR3 velocities. Nine trials vary both radial speeds by one quoted error. The range is a sensitivity check.</p>
 ${r?'<h3>Recheck with Gaia positions</h3>'+stat('Gaia-only nominal',fmt(r.au,0)+' AU')+stat('Median of 19,999 draws',fmt(r.au50,0)+' AU')+stat('5th–95th percentile',fmt(r.au5,0)+'–'+fmt(r.au95,0)+' AU')+stat('Time · same percentiles',fmt(r.yr5,0)+' to '+fmt(r.yr95,0)+' yr')+'<p>Full five-parameter covariance with independent Gaussian radial speeds. The calculation shares velocities with the first estimate. Small velocity errors grow over thousands of years.</p>':''}
 ${t.a===5449?'<p>Webb imaged the giant planet around Epsilon Indi A. The catalog gives its orbital scale as 15.76 AU. Even the modeled closest pass is over a thousand times that scale. GJ 1061 has a low constant-velocity probability in Gaia, so treat the trajectory cautiously.</p><a href="https://science.nasa.gov/asset/webb/epsilon-indi-ab-exoplanet-miri-image/">Webb planet image ↗</a>':''}
 ${r&&r.rv_alt?'<p>Ross 867 belongs to a binary. Substituting −33.9861 km/s gives '+fmt(r.rv_alt,0)+' AU. Its instantaneous velocity may differ from the system velocity. This encounter is especially uncertain.</p>':''}
 <h3>What the screen covers</h3><p>3,360,528 pairs from 2,593 stars yielded 1,826 approaches within 1 pc and ±100,000 years with relative speeds of at least 10 km/s. 292 pairs include a linked planet host. Unresolved companions and Galactic gravity are omitted. The closest approaches are sensitive to the adopted velocities.</p>`);
 chooser14('pair16',f.map((q,i)=>[i,title2(q)]),flight16,n=>{flight16=+n;year16=0;tracks16()});
 let {g,cv,say,line,dot}=tenPlot('passView16');
 let p=(i,y)=>['x','y','z'].map(k=>i*t['delta'+k]+(t['velocity'+k]+i*t['relative'+k])*y*1.022712165e-6);
 let edges=[p(0,center-span),p(0,center+span),p(1,center-span),p(1,center+span)],mid=edges[0].map((x,i)=>(x+edges[3][i]+edges[1][i]+edges[2][i])/4);
 let sub=v=>v.map((x,i)=>x-mid[i]);let zoom=288/Math.max(...edges.map(v=>Math.hypot(...sub(v))));
 let render=orbitDrag16(cv,proj=>{
  g.fillStyle='#050b17';g.fillRect(0,0,940,732);glow13(g,470,349,355,'#19355a');
  let pt=(i,y)=>{let [x,z]=proj(sub(p(i,y)));return [470+x*zoom,357-z*zoom]};
  for(let j=1;j<=4;j++){g.beginPath();for(let i=0;i<=100;i++){let [x,y]=proj([72*j*cos(i*pi/50),72*j*sin(i*pi/50),0]);g.lineTo(470+x,357-y)}g.strokeStyle='#27405b';g.stroke()}
  g.setLineDash([5,5]);line(...pt(0,t.years),...pt(1,t.years),'#ffffff',2);g.setLineDash([]);
  let d=Math.hypot(...sub(p(0,year16)).map((v,i)=>v-sub(p(1,year16))[i]));
  say((year16>=0?'+':'')+fmt(year16,0)+' yr',28,48,'#ffffff',27);say(fmt(d*206264.806,0)+' AU apart',28,86,cool15,24);
  for(let i of [0,1]){let c=[aqua15,amber15][i],u=pt(i,year16);line(...pt(i,center-span),...pt(i,center+span),c+'80',2);line(...pt(i,center-span),...u,c,3);glow13(g,...u,37,c);dot(...u,c,8);crosshair13(g,...pt(i,t.years),12,c);dot(38+440*i,691,c,6);say(title(i?b:a),58+440*i,700,c,24)}
 });
 let set=x=>{year16=+x;$('year16').value=year16;render()};$('year16').oninput=e=>set(e.target.value);$('now16').onclick=()=>{year16=0;if(close)tracks16();else set(0)};$('closest16').onclick=()=>set(t.years)
}
function across16(){
 if(!tourCache16){
  let a=load('tour16'),r=rowObjects(a.keys);
  function xyz(l,b,t){let d=34+17.8*(t+2.6);return [d*cos(l*rad)*cos(b*rad),d*sin(l*rad)*cos(b*rad),d*sin(b*rad)]}
  tourCache16={r,xyz,targets:r.map(v=>xyz(v.l,v.b,Math.log10(v.pc*206264.806))),cloud:a.points.map(([i,l,b,t])=>[i,xyz(l,b,t)])}
 }
 let {r,xyz,targets,cloud}=tourCache16,o=r[route16],n=route16;
 let lg=['Solar System','Nearby stars','Milky Way','Local Group','Local volume','Galaxy survey','Deep sky'],cl=[amber15,'#74e5d9','#a4caff','#ffe5a0','#feb197','#bcafff','#fa9ad8'];
 let dist=o.pc<.001?fmt(o.pc*206264.806,o.name==='Moon'?5:2)+' AU':o.pc<1000?fmt(o.pc,3)+' pc':o.pc<1e6?fmt(o.pc/1e3,2)+' kpc':fmt(o.pc/1e6,2)+' Mpc';
 let light=o.light_yr<1?fmt(o.light_yr*31557600,2)+' seconds':o.light_yr>1e9?fmt(o.light_yr/1e9,3)+' billion years':o.light_yr>1e6?fmt(o.light_yr/1e6,2)+' million years':fmt(o.light_yr,2)+' years';
 tab(menu16()+`<div class=ey>Earth outward · logarithmic distance</div><h2>Across the observable sky</h2><div class=row><button id=prev16>←</button><select id=route16 aria-label="Journey stop"></select><button id=next16>→</button></div>
 ${scopeCanvas('journey16',940,880)}
 <p>Rotate with a drag. Tap a marked object or step outward with the arrows. Rings in the Galactic plane show powers of ten in AU. Marker sizes are illustrative.</p>
 <div class=row>${lg.map((k,i)=>'<small style="color:'+cl[i]+'">● '+k+'</small>').join(' ')}</div>`,
 `<div class=ey>${lg[o.zone]} · stop ${n+1} / ${r.length}</div><h2>${o.name}</h2>
 ${stat('Light travel',light)+stat(o.zone===6?'Comoving distance':'Distance',dist)+stat('RA / Dec',fmt(o.ra,4)+'° / '+fmt(o.dec,4)+'°')+stat('Galactic l / b',fmt(o.l,3)+'° / '+fmt(o.b,3)+'°')}
 <div class=row><button id=study16 class=on>${labs[o.field]} ↗</button><button id=goto16>Spatial map ↗</button></div>
 <h3>Where the observations connect</h3>
 ${[[5,'Jupiter and a quasar'],[10,'Two planetary systems'],[14,'An icy disk in Orion'],[17,'Andromeda in depth'],[18,'A changing source in NGC 300'],[19,'Gas and dust in M74'],[20,'Light from the distant past']].map(([i,k])=>'<div style="margin:6px 0">'+button14(k,'route16='+i+';across16()',i===n)+'</div>').join('')}
 <p>Directions use Galactic coordinates. A logarithmic radius brings 18 orders of magnitude into view. Earth is at the center. The Solar System uses December 12, 2026 at 00 UTC. Farther objects retain catalog epochs and use their own light travel times.</p>
 <p>${fmt(cloud.length,0)} background markers sample the atlas catalogs. Catalogs overlap and differ in coverage. Empty regions do not establish physical voids. The outer survey uses redshift distances. Deep objects use comoving distances.</p>`);
 let go16=i=>{route16=(+i+r.length)%r.length;across16()};
 chooser14('route16',r.map((v,i)=>[i,v.name]),n,go16);$('prev16').onclick=()=>go16(n-1);$('next16').onclick=()=>go16(n+1);
 $('study16').onclick=()=>{if(o.field===58)return selectPair16(n===12?4544:5449);if(o.field===55)step15=[0,1,2,3,4,5,6,7,8,9,0,0,0,12,0,14][n];if(n===9)return openPlanets('Proxima Cen');if(n===18)mark15=0;openField(o.field)};
 $('goto16').onclick=()=>{if(n===0)return openField(12);if(n<9)return level(0,o.name);if(o.zone===1)return level(1,['Proxima Centauri','CNS5 5449','CNS5 919','CNS5 4259'][n-9]);if(n===20)return level(5,'SDSS J114356.35+025954.7');custom13={family:['sun','near','disc','group','field15','web','deep'][o.zone],name:o.name,ra:o.ra,dec:o.dec,pc:o.pc,origin:60};openField(42)};
 let {cv,g,line,say,dot}=tenPlot('journey16'),picks=[];
 orbitDrag16(cv,proj=>{
  picks=[];g.fillStyle='#030713';g.fillRect(0,0,940,880);glow13(g,470,445,422,'#193863');
  let pt=v=>{let [x,y,z]=proj(v);return [470+x,445-y,z]};
  for(let j of [0,3,6,9,12,15]){g.beginPath();for(let i=0;i<=144;i++){let [x,y]=pt(xyz(i*2.5,0,j));g.lineTo(x,y)}g.strokeStyle='#294465';g.lineWidth=1;g.stroke()}
  for(let [i,v] of cloud){let [x,y,z]=pt(v);g.globalAlpha=clamp(.52+z/900,.18,.86);g.fillStyle=cl[i];let w=1.9+z/420;g.fillRect(x-w/2,y-w/2,w,w)}
  g.globalAlpha=1;let [x,y]=pt(targets[n]);line(470,445,x,y,aqua15,2);dot(470,445,'#ffffff',5);
  let labels=[];let order=[n,14,17,20,18,10,16,19,5,9,13,12,15,6,8];
  for(let [i,t] of targets.entries()){let [u,v]=pt(t),c=cl[r[i].zone];glow13(g,u,v,16,c);let k=solar.indexOf(r[i].name);if(k>=0)ball(g,k,u,v,i===n?13:6);else dot(u,v,c,5);picks.push([u,v,i])}
  crosshair13(g,x,y,20,aqua15);
  for(let i of new Set(order)){
   let [u,v]=picks[i],label=r[i].name;g.font='21px system-ui';let w=g.measureText(label).width,X=clamp(u+14,14,915-w),Y=clamp(v-17,58,850);
   if(labels.some(([a,b,h])=>X<a+h+14&&X+w+14>a&&Math.abs(Y-b)<32))continue;
   labels.push([X,Y,w]);g.strokeStyle='#030714';g.lineWidth=7;g.strokeText(label,X,Y);say(label,X,Y,i===n?aqua15:'#d4dff6',21)
  }
  say('GALACTIC PLANE   /   LOG AU',24,39,cool15,19);say('EARTH  →  '+o.name.toUpperCase(),24,848,aqua15,23)
 },(x,y)=>{let p=picks.map(([u,v,i])=>[Math.hypot(x-u,y-v),i]).sort((a,b)=>a[0]-b[0])[0];if(p[0]<29)go16(p[1])})
}
