let barCache17,clusterCache17,tideCache17,cut17=2,view17=0,cloud17=0,host17=0,phase17=0,frame17=0,halo17=0;
const cl17=['#74d9ff','#ffd386','#ff83a5','#b7f3a6','#cbc2ff'];
function tag17(c,s){return `<span style="color:${c};margin-right:12px">● ${s}</span>`}
function bar17(){
 let B=barCache17??=load('bar17'),rows=rowObjects(B.peaks),names=['Webb layers','Roman','2.12 μm','4.70 μm','Webb bands'];
 tab(menu16()+`<div class=ey>Orion Bar · 60″ field · 390 pc assumed</div><h2>Where the cloud changes</h2>
 <div class=row>${names.map((v,i)=>button14(v,'view17='+i+';bar17()',view17===i)).join('')}</div>
 ${scopeCanvas('gas17',760,760)}
 <p>North up · east left. ${['Blue traces ionized hydrogen, green highlights aromatic emission and red traces molecular hydrogen.','Roman F158 in blue and F213 in red, with their mean in green. Black flecks include masked pixels.','Webb F212N minus F210M. Vertical stripes remain in this image.','Webb F470N minus F480M. Several molecular ridges overlap.','Webb F187N, F335M and F470N in blue, green and red, including their backgrounds.'][view17]} Each channel has its own stretch.</p>
 <div class=row><button onclick="custom13={family:'disc',name:'Orion Bar',ra:83.835312,dec:-5.41957,pc:390,origin:61};openField(42)">One sky ↗</button><button onclick="openField(57)">114–426 disk ↗</button></div>`,
 `<div class=ey>Webb 2022 · Roman 2026</div><h2 id=strip17></h2>
 <input type=range id=cut17 min=0 max=12 aria-label="Strip offset" style="width:100%" value="${cut17}">
 <div class=row>${button14('Separated','pick17(2)')+button14('Aligned','pick17(9)')+button14('Center','pick17(6)')}</div>
 <p>Follow the white arrow into the cloud. The circles mark the peaks in the chart. Move the strip across 13 parallel cuts.</p>
 <div class=row>${button14('Webb layers','cloud17=0;bar17()',!cloud17)+button14('Roman check','cloud17=1;bar17()',!!cloud17)}</div>
 <p>${(cloud17?['Pa α','Br α','F158 · 2','F158 · 3','F213 · 2']:['Pa α','3.35 μm','H₂ 2.12','H₂ 4.70']).map((s,i)=>tag17(cl17[i],s)).join('')}</p>
 ${scopeCanvas('profile17',760,345)}<div id=measure17></div>
 <p>Each curve spans its own minimum to maximum. Webb filter differences approximate emission. Roman’s broader filters blend multiple features. The October commissioning images preceded final focus. Alignment here cannot establish gas motion.</p>
 <h3>Across the front</h3><p>In 11 strips with both hydrogen recombination peaks away from the boundary, the aromatic proxy peaks a median 12.8″ beyond Pa α. The two molecular tracers peak about 27″ beyond it. Several ridges compete for the brightest point.</p>`);
 let im=new Image(),cv=$('gas17'),g=cv.getContext('2d');
 function draw(){
  if(!cv.isConnected||!im.naturalWidth)return;
  let r=rows[cut17],q=B.profiles[cut17],ks=cloud17?[0,1,11,12,5]:[0,2,3,4],a=155.79*Math.PI/180;
  let xy=(s,d=r.strip)=>[380+760/60*(-sin(a)*s-cos(a)*d),380+760/60*(-cos(a)*s+sin(a)*d)];
  g.drawImage(im,0,0,760,760);g.beginPath();
  for(let [s,d] of [[-24,-1.2],[20,-1.2],[20,1.2],[-24,1.2]])g.lineTo(...xy(s,r.strip+d));
  g.closePath();g.fillStyle='#08132666';g.fill();g.strokeStyle='#ffffffbb';g.lineWidth=1.8;g.stroke();
  g.beginPath();g.moveTo(...xy(18,r.strip-1.2));g.lineTo(...xy(20));g.lineTo(...xy(18,r.strip+1.2));g.strokeStyle='#fff';g.lineWidth=4;g.stroke();
  g.fillStyle='#020919b5';g.fillRect(18,680,178,60);g.fillStyle='#fff';g.fillRect(41,720,760/6,3);g.font='22px system-ui';g.fillText('10″ · 3,900 AU',34,709);
  let {line,say,dot}=tenPlot('profile17');
  for(let j=-20;j<=20;j+=10){let x=29+(j+24)*15.5;line(x,19,x,280);say(j+'″',x-17,317)}
  ks.forEach((k,i)=>{
   let v=q[k],m=Math.min(...v),M=Math.max(...v),X=j=>29+j*3.1,Y=j=>273-231*(v[j]-m)/(M-m||1),p=v.indexOf(M);
   for(let j=1;j<v.length;j++)line(X(j-1),Y(j-1),X(j),Y(j),cl17[i],3);
   dot(X(p),Y(p),cl17[i],6);g.beginPath();g.arc(...xy(-24+p*.2),7+i*1.9,0,2*pi);g.lineWidth=4;g.strokeStyle=cl17[i];g.stroke()
  });
  txt('strip17','Strip '+(cut17+1)+' / 13   ·   '+r.strip+'″');
  html('measure17',(r.reliable?stat('Pa α to 3.35 μm',fmt(r.gap_aromatic,1)+'″  ·  '+fmt(390*r.gap_aromatic,0)+' AU'): '<p>Ionized peak at the field edge. Excluded from the summary.</p>')+
   (cloud17?stat('F158 minus Pa α · two frames',fmt(r.gap_f158_2,1)+'″ / '+fmt(r.gap_f158_3,1)+'″')+stat('F213 minus Pa α',fmt(r.gap_f213_2,1)+'″ / '+fmt(r.gap_f213_3,1)+'″'):stat('4.70 minus 2.12 μm peak',fmt(r.split,1)+'″ · '+fmt(Math.abs(r.split)*390,0)+' AU apart')+stat('Peak range at ±10% subtraction',fmt(r.stable,1)+'″'))+
  '<p>'+(r.stable>1?'One molecular peak switches ridges when the background scale changes.':'Both molecular peaks stay within 1″ under the subtraction test.')+' Distances are projected. A brighter ridge can be farther along the same line of sight.</p>')
 }
 im.onload=draw;im.src=B.views[view17];$('cut17').oninput=e=>{cut17=+e.target.value;draw()}
}
function pick17(j){$('cut17').value=j;$('cut17').dispatchEvent(new Event('input'))}
function grav17(){
 let t=tideCache17??=rowObjects(load('tides17')),{s,f}=passData16(),k=['shift_au','weak','strong'][halo17],r=t[flight16],u=f[flight16],name=id=>id===4259?'Ross 867':s.get(id).host||s.get(id).name,pair=x=>name(x.a)+' × '+name(x.b);
 let max=t.reduce((i,v,j)=>Math.abs(v[k])>Math.abs(t[i][k])?j:i,0);
 tab(menu16()+`<div class=ey>Milky Way · ±100,000 years from 2016</div><h2>How much does gravity change a pass?</h2>
 <div class=row>${['Standard halo','80% halo','120% halo'].map((v,i)=>button14(v,'halo17='+i+';grav17()',i===halo17)).join('')}</div>
 ${scopeCanvas('tide17',880,620)}
 <p>${tag17(cl17[0],'Closer')+tag17(cl17[1],'Farther')} Select a point to follow that pair. Both axes are logarithmic. The bottom row includes shifts below 0.0001 AU.</p>
 <p>The horizontal axis shows the full range when each radial velocity varies by one reported error. The vertical axis shows the absolute change after integrating the two orbits through the Galaxy. Equal values lie on the dashed line.</p>`,
 `<div class=ey>1,826 stellar pairs within the 25 pc sample</div><h2>${pair(u)}</h2>
 <select id=tidePick17 style="max-width:100%" aria-label="Choose stellar pair"></select>
 <div class=row>${button14('Largest shift','flight16='+max+';grav17()')+button14('Closest pass','flight16=0;grav17()')+button14('Epsilon Indi','flight16=26;grav17()')}</div>
 ${stat('Straight path',fmt(u.au,2)+' AU')+stat('With Galactic gravity',fmt(u.au+r[k],2)+' AU')+stat('Signed change',fmt(r[k],5)+' AU')+stat('Radial velocity range width',fmt(r.rv_span,1)+' AU')+stat('Baseline time shift',fmt(r.shift_yr*365.25,2)+' days')+stat('Baseline step check',fmt(r.step_au,6)+' AU')}
 <div class=row><button onclick="year16=0;openField(58)">Rotate 3D tracks ↗</button><button onclick="haloHome('ngc0104')">Halo orbits ↗</button></div>
 <h3>Which measurement matters?</h3><p>The baseline median shift is 0.40 AU. All 1,826 radial velocity ranges are wider than their corresponding shifts. This sensitivity test omits other measurement errors and binary motion.</p>
 <p>The halo switch changes the dark halo normalization. Both stars feel much of the same acceleration. For this pair, an isolated one-solar-mass focusing estimate gives ${fmt(r.focus_1sun,3)} AU of additional bending toward each other. That separate estimate assumes the nominal pass is the incoming impact parameter. The displayed Galactic calculation excludes mutual gravity.</p>`);
 let sel=$('tidePick17');sel.innerHTML=f.map((v,i)=>opt(i,pair(v))).join('');sel.value=flight16;sel.onchange=()=>{flight16=+sel.value;grav17()};
 let {cv,g,line,say,dot}=tenPlot('tide17'),x=a=>112+Math.log10(Math.max(1,a))*129,y=a=>506-79*Math.log10(Math.max(.0001,a)*10000);
 for(let i=0;i<=5;i++){let j=x(10**i);line(j,30,j,506);say(['1','10','100','1k','10k','100k'][i],j-9,542)}
 for(let i=-4;i<=2;i++){let j=y(10**i);line(104,j,836,j);say(String(10**i),12,j+7)}
 g.setLineDash([7,7]);line(x(1),y(1),x(100),y(100),'#c7d4ea',2);g.setLineDash([]);say('Gravity shift  /  AU',520,62);say('Radial velocity range  /  AU',297,597);
 let p=t.map(v=>[x(v.rv_span),y(Math.abs(v[k]))]);p.forEach(([a,b],i)=>dot(a,b,t[i][k]<0?'#74d9ff88':'#ffd38688',3.5));
 g.beginPath();g.arc(...p[flight16],13,0,2*pi);g.lineWidth=3;g.strokeStyle='#fff';g.stroke();
 cv.onclick=e=>{let b=cv.getBoundingClientRect(),a=(e.clientX-b.left)*cv.width/b.width,h=(e.clientY-b.top)*cv.height/b.height,dist=28;p.forEach(([x,y],i)=>{let d=Math.hypot(x-a,y-h);if(d<dist){flight16=i;dist=d}});if(dist<28)grav17()}
}
function cluster17(){
 let D=clusterCache17??=load('cluster17'),stars=rowObjects(D.stars),s=stars[host17],host=s.hostname,band=host17?'f106':frame17?'f213':'f062',of=k=>rowObjects(D[k]).filter(r=>r.host===host),nb=of('neighbors'),sig=of('signal').find(v=>v.phase===phase17),pts=of('phase').filter(v=>v.phase===phase17),pair=nb.find(r=>r.band===band&&r.group!=='NW');
 tab(menu16()+`<div class=ey>NGC 6811 · Roman and Gaia</div><h2>Which star supplied the light?</h2>
 <div class=row>${stars.map((o,i)=>button14(o.hostname,'host17='+i+';cluster17()',i===host17)).join('')}${host17?'':button14('F062','frame17=0;cluster17()',!frame17)+button14('F213','frame17=1;cluster17()',!!frame17)}</div>
 ${scopeCanvas('binary17',740,740)}
 <p>Roman WFI · 14 November 2026 · 13″ across · north up, east left. The gold circle shows the published 3σ exclusion radius for a false transit source. Blue rings mark catalog positions. Bright rays come from the telescope.</p>
 ${stat(pair.group+' source · separation',fmt(pair.sep,3)+'″')+stat('Flux relative to host',fmt(100*pair.ratio,2)+'%')+stat('Radius sensitivity',fmt(pair.radius_pct,2)+'%')}
 <p>If the aperture includes all of this neighbor’s light in this filter, the inferred planet radius would need the increase shown above. Kepler has a different bandpass and its pipeline includes a crowding correction. No radius was revised.</p>
 ${host17?`<h3>One moving neighbor and a second source</h3><p>The southwest source aligns with KOI 2115 B in Furlan et al. (2017). A fainter source 4.87″ northwest appears in four other filters. The original 2013 report describes a roughly two-magnitude contrast at 4.9″. Neither identification fits both clues securely.</p>
 ${scopeCanvas('gaia17',740,355)}<input type=range value=2026.87 min=2009.5 max=2026.87 step=.01 aria-label="Gaia projection year" style="width:100%" id=epoch17><p id=eRead17></p>
 <p>Slide along Gaia’s predicted separation. The gold bar shows the catalog uncertainty at an illustrative 2012.5 epoch. Blue points show six Roman measurements grouped at late 2026. Different motion in declination, by 18.39 mas/yr, argues against a common orbit.</p>`:'<h3>A source outside the transit circle</h3><p>The northeast source appears in 11 clean fits across seven filters. Its light relative to the host rises toward the infrared. Its nature and distance remain open.</p>'}
 <h3>Light in each filter</h3>${scopeCanvas('contrast17',740,315)}<p>${host17?'Blue shows the southwest source. Gold shows the northwest source.':'Blue shows the northeast source.'} Heights give the percentage of host light on a logarithmic scale. Repeated filters show separate catalog fits. Missing bands lack accepted fits.</p>
 <div class=row><button onclick="level(2,'NGC 6811')">Cluster in 3D ↗</button><button onclick="openField(66)">Transit pixels ↗</button><button id=sky17>One sky ↗</button></div>`,
 `<div class=ey>Kepler · 2009–2013 archive</div><h2>${host} b</h2>
 <div class=row>${[-.25,0,.25].map((v,i)=>button14(['−¼ orbit','Transit','+¼ orbit'][i],'phase17='+v+';cluster17()',phase17===v)).join('')}</div>
 ${scopeCanvas('flux17',780,395)}
 ${stat('Windows used',sig.events)+stat('Mean central dip',fmt(sig.ppm,0)+' ppm')+stat('95% quarter bootstrap',fmt(sig.lo,0)+' to '+fmt(sig.hi,0)+' ppm')+stat('Early / late',fmt(sig.first,0)+' / '+fmt(sig.late,0)+' ppm')}
 <p>The chart stacks half-hour bins and shows standard errors. The dip gives equal weight to each event. Shift by a quarter orbit to test the same procedure away from transit.</p>
 <h3>Inside Mercury’s orbit</h3>
 ${scopeCanvas('orbits17',780,496)}
 <div class=row>${tag17(cl17[0],'Kepler-66 b')+tag17(cl17[1],'Kepler-67 b')+tag17('#a8adbf','Mercury')}</div>
 <input type=range id=day17 min=0 max=90 step=.25 value=0 aria-label="Days from reference phase" style="width:100%"><p id=daytext17></p>
 <p>Drag to rotate. Three separate systems share a scale and an illustrative starting direction. The cluster planets follow circular models. Mercury uses its J2000 ellipse. Markers are enlarged.</p>
 ${stat('Period',fmt(s.pl_orbper,5)+' days')+stat('Semimajor axis',fmt(s.pl_orbsmax,4)+' AU')+stat('Starlight to planet',fmt(s.light_s,1)+' s')}
 <div class=row><button onclick="openPlanets('${host}')">Planet system ↗</button><button onclick="level(0,'Mercury')">Mercury ↗</button></div>`);
 $('sky17').onclick=()=>{custom13={family:'disc',name:host,ra:s.ra,dec:s.dec,pc:s.sy_dist,origin:63};openField(42)};
 {
  let {dot,line,say}=tenPlot('contrast17'),filters=['f062','f087','f106','f129','f146','f158','f184','f213'],X=i=>119+i*80,Y=f=>240-101*Math.log10(f/.25);
  for(let v of [.25,1,4,16]){line(78,Y(v),710,Y(v));say(v+'%',5,Y(v)+7)}
  filters.forEach((v,i)=>{say(v.toUpperCase(),X(i)-28,287,v===band?'#fff':'#9db1c9',20);nb.filter(n=>n.band===v).forEach((n,j)=>{let c=cl17[+(n.group==='NW')],x=X(i)+j*8;line(x,252,x,Y(n.ratio*100),c,2);dot(x,Y(n.ratio*100),c,6)})})
 }
 if(host17){
  let vals=rowObjects(D.relative);
  function chart(){
   let {line,say,dot}=tenPlot('gaia17'),X=x=>108+(x-2009)*32,Y=y=>283-(y-3.45)*870;
   for(let v of [3.5,3.6,3.7]){line(94,Y(v),710,Y(v));say(v+'″',20,Y(v)+7)}
   for(let v of [2010,2015,2020,2025])say(String(v),X(v)-23,328);
   const pos=t=>{let f=(t-2009.5)/17.37;return Math.hypot(vals[0].east*(1-f)+vals[3].east*f,vals[0].north*(1-f)+vals[3].north*f)};
   for(let i=1;i<=90;i++){let a=2009.5+i*.193;line(X(a-.193),Y(pos(a-.193)),X(a),Y(pos(a)),'#bef1c6',3)}
   let x=X(2012.5);line(x,Y(3.477),x,Y(3.625),cl17[1],4);dot(x,Y(3.551),cl17[1],7);
   for(let n of nb.filter(q=>q.group==='SW'))dot(X(2026.87),Y(n.sep),cl17[0],5);
   let y=+$('epoch17').value;line(X(y),26,X(y),278,'#ffffff77',2);dot(X(y),Y(pos(y)),'white',7);
   txt('eRead17',fmt(y,2).replace(',','')+'  ·  '+fmt(pos(y),3)+'″ projected separation')
  }
  $('epoch17').oninput=chart;chart()
 }
 let im=new Image(),cv=$('binary17');
 im.onload=()=>{
  if(!cv.isConnected)return;let {g,say,line}=tenPlot(cv.id);g.drawImage(im,0,0,740,740);
  function circle(x,y,r,c){g.strokeStyle=c;g.lineWidth=2.8;g.beginPath();g.arc(x,y,r,0,2*pi);g.stroke()}
  circle(370,370,(host17?.75:.44)*740/13,cl17[1]);
  for(let n of [pair,...nb.filter(v=>v.group==='NW'&&v.band==='f062')]){
   let x=370-740*n.east/13,y=370-740*n.north/13;
   if(n.group==='NW')g.setLineDash([5,4]);circle(x,y,24,cl17[0]);g.setLineDash([]);
   let w=n.group==='NW'?'NW · F062 position':n.group+' · '+fmt(n.sep,2)+'″';
   g.fillStyle='#040911dd';g.fillRect(x-64,y-65,n.group==='NW'?224:151,33);say(w,x-58,y-41,cl17[0],22)
  }
  say(band.toUpperCase(),30,47,'#fff',26);line(37,694,37+740/13,694,'#fff',4);say('1″',108,702,'#fff')
 };im.src=D.images[band];
 let {line,dot,say}=tenPlot('flux17'),X=x=>411+x*40,Y=y=>138-y*.112;
 for(let j=-1500;j<=500;j+=500){line(86,Y(j),741,Y(j),j?'#2c4058':'#8490a4');say(String(j),9,Y(j)+7)}
 for(let i=-8;i<=8;i+=4)say(i+'h',X(i)-12,365);say('Relative light  /  ppm',91,41);
 pts.forEach((r,i)=>{let x=X(r.hour),y=Y(r.ppm);line(x,Y(r.ppm-r.se),x,Y(r.ppm+r.se),'#8594ad',2);if(i)line(X(pts[i-1].hour),Y(pts[i-1].ppm),x,y,cl17[host17],2);dot(x,y,cl17[host17],5)});
 let o=$('orbits17'),redraw=orbitDrag16(o,proj=>{
  let {g,line,dot,say}=tenPlot(o.id),day=+$('day17').value;
  txt('daytext17','Day '+fmt(day,2)+'  ·  '+fmt(day/s.pl_orbper,2)+' revolutions of '+host+' b');
  let ell=[...stars.map(v=>[v.pl_orbsmax,0,v.pl_orbper]),[Elements[0][0],Elements[0][1],87.969]];
  let dots=[];ell.forEach(([a,e,P],i)=>{
   let loc=l=>{let [x,y,z]=proj([a*(cos(l)-e),a*Math.sqrt(1-e*e)*sin(l),0]);return [390+x*480,245-y*480,z]};
   let c=i===2?'#a8adbf':cl17[i],prev=loc(0);
   for(let j=1;j<=192;j++){let v=loc(j*pi/96);line(prev[0],prev[1],v[0],v[1],c+(i===host17?'dd':'88'),i===host17?3:1.6);prev=v}
   let m=2*pi*day/P,E=m;for(let j=0;j<6;j++)E-=(E-e*sin(E)-m)/(1-e*cos(E));dots.push([...loc(E),c,i===host17?10:6])
  });
  let w=g.createRadialGradient(390,245,0,390,245,56);w.addColorStop(0,'#ffdda7cc');w.addColorStop(1,'#ff994400');dot(390,245,w,56);dots.push([390,245,0,'#fff4cc',13]);dots.sort((a,b)=>a[2]-b[2]).forEach(([x,y,z,c,r])=>dot(x,y,c,r));line(34,425,82,425,"#fff",3);say('0.1 AU',35,458)
 });$('day17').oninput=redraw
}
