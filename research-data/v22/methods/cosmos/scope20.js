function series20(k){return cache19[k+'20']??=load(k+'20')}
let watch20=452,plane20=3,area20='arches',idx20=1,star20='',factor20=1,arrows20=true,frame20=0,far20=0,mass20=3,future20=2,day20=213,sn20=1339609,chart20=false;
const sea20='#6ceadd',amber20='#ffc178',violet20='#bbadff',ink20='#172b43';
function add20(){
 let c=rowObjects(series20('sky'));
 for(let r of c){r.lt=Math.log10(r.seconds);r.lp=Math.log10(r.pc)}
 return c.concat(rowObjects(series20('stretch').events).map(r=>({name:'DES '+r.cid,zone:6,source:'des',idx:r.cid,l:r.l,b:r.b,ra:r.ra,dec:r.dec,lp:Math.log10(r.mpc*1e6),lt:Math.log10(r.gyr*3.15576e16)})))
}
function crop20(image,s,list,width,callback){
 let {g,cv,say,line,dot}=tenPlot('crop20'),im=new Image(),w=401/factor20,x0=clamp(s.x+.5-w/2,0,401-w),y0=clamp(s.y+.5-w/2,0,401-w),k=840/w;
 function pos(r){return [(r.x+.5-x0)*k,(r.y+.5-y0)*k]}
 im.onload=()=>{
  g.drawImage(im,x0,y0,w,w,0,0,840,840);
  if(arrows20)for(let r of list){
   let [x,y]=pos(r);if(x<0||x>840||y<0||y>840)continue;
   if(r.Name){let len=3.1*Math.sqrt(factor20),c=r.rank==='likely'?sea20:r.rank==='field'?amber20:violet20;line(x,y,x-r.east_fit*len,y-r.north_fit*len,c,2);dot(x,y,c,2.2)}
   else if(r.test)halo19(g,x,y,5,r.change<0?'#5aefd1a1':'#ffbf7ab3',1.7)
  }
  let [x,y]=pos(s);halo19(g,x,y,18,'#021525',6);halo19(g,x,y,18,'#ffffff',2.5);
  let str=s.Name||'B '+s.id,X=clamp(x+21,14,825-str.length*17),Y=clamp(y-21,41,760);g.fillStyle='#030b1de8';g.fillRect(X-7,Y-26,str.length*17+10,37);say(str,X,Y,'#fff',23);
  g.fillStyle='#030b1de8';g.fillRect(0,785,840,55);let scale=(width>30?5:2)/factor20;line(25,813,25+scale*840*factor20/width,813,'white',4);say(scale+'″',150,821);say('N ↑    E ←',673,821)
 };im.src=image;
 cv.onclick=e=>{let b=cv.getBoundingClientRect(),a=list.map(r=>{let [x,y]=pos(r);return Math.hypot(x-(e.clientX-b.left)*840/b.width,y-(e.clientY-b.top)*840/b.height)});if(Math.min(...a)<52)callback(list[a.indexOf(Math.min(...a))])}
}
const tools20=()=>`<div class=row>${[1,2,4].map(k=>button14(k+'×','factor20='+k+';study(lab)',factor20===k)).join('')}${button14(arrows20?'Hide marks':'Show marks','arrows20=!arrows20;study(lab)')}</div>`;
function rep20(){
 let d=series20('repeat'),t=rowObjects(d.tests),a=rowObjects(d.native),all=rowObjects(d.stars),s=all.find(r=>r.id===watch20),v=rowObjects(d.xyz).find(r=>r.id===watch20);
 let dates=['Oct 7 · 23:27','Oct 7 · 23:28','Oct 20 · 00:40','Oct 8 · 01:56','Oct 8 · 01:57','Oct 19 · 22:41'];
 for(let r of all){let c=t.filter(k=>k.id===r.id);r.test=c.length===4;r.change=c.reduce((n,k)=>n+k.mag,0)}
 let unit=p=>(p>0?'+':'')+fmt(p,1)+'%';
 let block=(k)=>{
  let q=t.filter(r=>r.id===watch20&&Number(r.band)===k),b=a.filter(r=>r.id===watch20&&Number(r.band)===k);
  return `<h3>F${k} · ${k===184?'Oct 7 → 20':'Oct 8 → 19'}</h3>${[10,11].map(h=>{let r=q.find(y=>y.chip===h),z=b.find(y=>y.chip===h);return stat('WFI'+h+' → 02', (r?unit(r.percent):'—')+'  /  '+(z?unit(z.percent):'—'))}).join('')}`
 };
 tab(menu16()+`<div class=ey>Roman · Sagittarius B2 · October 2026</div><h2>What changed in twelve days?</h2>
 <select id=which20 style="width:100%" aria-label="Roman exposure"></select>
 ${scopeCanvas('crop20',840,840)}${tools20()}
 <p>Tap a position. Marks show the average direction across four checks, including small changes consistent with noise. ${tag17(sea20,'Brighter')} ${tag17(amber20,'Fainter')} Purple flags gaps.</p>
 <p>Each row below uses the same display stretch across all three visits. The exposures at left and center are minutes apart.</p>
 ${scopeCanvas('stamps20',810,572)}`,
 `<div class=ey>Two bands · two measurement grids</div><h2>B ${s.id}</h2>
 <div class=row>${[452,184,688,174,309].map(k=>button14('B '+k,'watch20='+k+';study(71)',watch20===k)).join('')}</div>
 <select id=object20 aria-label="Repeat target" style="width:100%"></select>
 ${v?stat('Approx. RA / Dec',fmt(v.ra,6)+'° / '+fmt(v.dec,6)+'°'):''}
 <p>Each pair gives the change on the aligned image first, then the detector pixels. A dash means the measurement failed its quality checks.</p>
 ${block(184)+block(213)}
 <div class=row><button class=on id=prior20>See 2024–26 Webb images ↗</button><button onclick="jump18('Sagittarius B2')">3D sky ↗</button></div>
 <button onclick="openField(77)">Resolve the nearby source ↗</button><h3>Which sources held up?</h3>
 <p>Of 205 sources with four usable aligned comparisons, B 452 brightened and B 184 faded by over 0.10 magnitude in each. Only B 452 cleared the same threshold on all four native comparisons. Two native estimates are close to the cutoff.</p>
 <p>B 688 shows no consistent October trend. Its earlier Webb brightening spans two years. These short intervals test a different question.</p>
 <p>Each change uses 40 nearby controls. Both early detectors share a later image, so their errors can overlap. Blends, camera sampling and commissioning artifacts remain possible. These are follow-up leads.</p>`);
 function choose(k){watch20=+k;study(71)}
 select19('object20',all.map(r=>[r.id,'B '+r.id+(r.test?' · four checks':' · partial')]),watch20,choose);
 select19('which20',d.pix.map(([b,h],i)=>[i,'F'+b+' · '+dates[i]+' UTC · WFI'+h]),plane20,k=>{plane20=+k;study(71)});
 $('prior20').onclick=()=>{pick19=watch20;zoom19=true;band19='b212';openField(67)};
 crop20(d.pix[plane20][2],s,all,44.11,r=>choose(r.id));
 let {g,say}=tenPlot('stamps20');
 d.pix.forEach(([b,h,img],i)=>{let u=new Image(),x=i%3*270,y=Math.floor(i/3)*286;u.onload=()=>{g.drawImage(u,s.x+.5-11,s.y+.5-11,22,22,x+8,y+5,252,237);halo19(g,x+134,y+123,33,'#8cfce8',1.5);say('F'+b+' · '+dates[i].split(' ·')[0]+' / '+h,x+12,y+271,'#bfddf0',20)};u.src=img})
}
function twin20(){
 let d=series20('twins')[area20],a=rowObjects(d.stars),s=a.find(r=>r.Name===star20)||a.find(r=>r.test&&r.rank==='likely'),arches=area20==='arches',im=d.images[idx20],wide=!im[3],title=arches?'Arches core':'Quintuplet field';
 let counts=a.filter(r=>r.rank==='likely'&&r.test).length;
 tab(menu16()+`<div class=ey>Hubble + Gaia · Webb · Roman</div><h2>${title}</h2>
 <div class=row>${['Arches','Quintuplet'].map((v,i)=>button14(v,'switch20('+i+')',arches===(i===0))).join('')}</div>
 <select id=epoch20 aria-label="Cluster exposure" style="width:100%"></select>
 ${scopeCanvas('crop20',840,840)}${tools20()}
 <p>${tag17(sea20,'Likely member')} ${tag17(amber20,'Field')} ${tag17(violet20,'Uncertain')}</p>
 <p>The vectors exaggerate measured motion. Marked positions use the first Webb visit. The Roman view spans 44″ with a central 19.6″ Webb sample. Missing pixels appear purple. Tap a star to inspect it.</p>`,
 `<div class=ey>Hosek et al. · catalog ID</div><h2>${s.Name}</h2>
 <select id=star20 aria-label="Choose star" style="width:100%"></select>
 ${stat('First Webb RA / Dec',fmt(s.ra_epoch,6)+'° / '+fmt(s.dec_epoch,6)+'°')+stat('Membership estimate',fmt(s.Pclust*100,0)+'%')+stat('F153M brightness',fmt(s.F153M)+' mag')+stat('Catalog role',s.test?'Held out':'Alignment subset')}
 <h3>East and north motion</h3>
 ${stat('Webb · mas/yr',fmt(s.east_fit)+' / '+fmt(s.north_fit))+stat('Hubble + Gaia · mas/yr',fmt(s.pmRA)+' / '+fmt(s.pmDE))+stat('Vector difference',fmt(s.err)+' mas/yr')+stat('2026 measurements',s.n)}
 <p>First Webb F212N epoch in ${arches?'August 2023':'August 2024'}, then September 2026. Later pointings share that first measurement. Relative positions use an affine frame tied to propagated catalog stars.</p>
 <h3>A motion check</h3>
 <p>${a.length} tracks passed. ${d.count} stars were held out of the frame fit, including ${counts} with membership probability at least 70%. Their combined held-out sample has a median discrepancy of ${fmt(d.med)} mas/yr.</p>
 <p>The older positions and motions came from the same catalog used to identify sources. A close match can favor agreement. Crowding and annual parallax also affect small shifts.</p>
 <div class=row><button id=map20>Find field in 3D ↗</button><button onclick="openField(73)">Andromeda motion ↗</button></div>`);
 function choose(k){star20=k;study(72)}
 $('map20').onclick=()=>jump18(title);
 select19('star20',a.map(r=>[r.Name,r.Name+' · '+r.rank]),s.Name,choose);
 select19('epoch20',d.images.map(([k,t,,w],i)=>[i,(w?'Webb '+k.slice(-5):'Roman '+k.slice(-4)).toUpperCase()+' · '+t.replace('T',' ')]),idx20,v=>{idx20=+v;study(72)});
 let set=wide?a.map(r=>({...r,x:200+(r.x-200)*.049/.11,y:200+(r.y-200)*.049/.11})):a;
 crop20(im[2],set.find(r=>r.Name===s.Name),set,wide?44.11:19.65,r=>choose(r.Name))
}
function switch20(i){area20=i?'pistol':'arches';idx20=1;star20='';study(72)}
function approachView20(){
 let d=series20('approach'),a=rowObjects(d.states).filter(r=>r.halo===frame20&&r.distance===(far20?784:761)),tr=rowObjects(d.trials),colors=[amber20,sea20];
 tab(menu16()+`<div class=ey>Local Group · December 2026</div><h2>Will Andromeda pass close?</h2>
 <div class=row>${['Disk frame','Halo frame'].map((v,i)=>button14(v,'frame20='+i+';study(73)',frame20===i)).join('')}${[761,784].map((v,i)=>button14(v+' kpc','far20='+i+';study(73)',far20===i)).join('')}</div>
 ${scopeCanvas('pair20',880,720)}
 <p>${tag17(amber20,'Full sample')} ${tag17(sea20,'Selected supergiants')} · Drag to rotate</p>
 <div id=years20></div><input type=range id=era20 style="width:100%" min=0 max=2.5 step=.025 value="${future20}" aria-label="Model time in billions of years">
 <div id=masslabel20></div><input type=range id=mass20 style="width:100%" min=1 max=6 step=.05 value="${mass20}" aria-label="Combined mass in trillions of solar masses">
 <p>Paths trace the relative position of M31 under point-mass gravity. A dot marks each quarter billion years. The short forecast omits extended halos, dynamical friction, M33, the Magellanic Clouds and cosmic expansion.</p>`,
 `<div class=ey>Two analyses of Gaia DR4</div><h2>Same sky, different motion</h2>
 <p>At 761 kpc the two estimates differ by ${fmt(d.delta,1)} km/s in the sky plane before correcting for our motion. The choice of stars matters more here than shifting the assumed distance by 23 kpc.</p>
 <div id=compare20></div><button onclick="openField(80)">Check against 32 satellites ↗</button>
 <p>The mass threshold is the total mass required for a bound, isolated pair at the adopted velocity and separation. A bound orbit can still miss the central galaxy. It gives no unique dark matter mass.</p>
 <p>Both inputs use the same solar velocity and distance setting here. The halo frame adds one published estimate of the disk’s motion relative to the outer halo. These calculations therefore differ from the original merger forecasts.</p>
 <div class=row><button onclick="openField(16)">M31 satellites ↗</button><button onclick="jump18('Andromeda')">Light horizons ↗</button></div>`);
 function orbit(r){
  let u=[r.x,r.y,r.z],v=[r.vx,r.vy,r.vz],h=.0025*1.022712165,acc=x=>x.map(k=>-d.gm*mass20*k/Math.hypot(...x)**3),path=[u];
  for(let i=1;i<=1000;i++){
   let b=acc(u);v=v.map((x,j)=>x+b[j]*h*.5);u=u.map((x,j)=>x+v[j]*h);b=acc(u);v=v.map((x,j)=>x+b[j]*h*.5);if(i%10===0)path.push(u)
  }return path
 }
 let paths=a.map(orbit),cv=$('pair20');
 let redraw=orbitDrag16(cv,proj=>{
  let {g,line,dot,say}=tenPlot(cv.id),p=x=>{let [u,v]=proj(x);return [440+.388*u,346-.388*v]};
  for(let r of [250,500,750]){g.beginPath();for(let j=0;j<=120;j++)g.lineTo(...p([r*cos(j*pi/60),r*sin(j*pi/60),0]));g.strokeStyle='#7baace40';g.stroke()}
  let glow=(x,y,c,r)=>{let gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,c+'bb');gr.addColorStop(1,c+'00');dot(x,y,gr,r);dot(x,y,c,6)};
  glow(440,346,'#dde8ff',55);say('Milky Way',461,375,'#daeaff',23);
  let [X,Y]=p(paths[0][0]);glow(X,Y,'#f1f7ff',27);say('M31 · start',clamp(X+14,12,726),clamp(Y-18,40,670),'white',23);
  let j=Math.round(future20*40);
  paths.forEach((path,i)=>{let col=colors[i];for(let k=1;k<path.length;k++){line(...p(path[k-1]),...p(path[k]),col+(k<=j?'ff':'60'),k<=j?4:2);if(k%10===0)dot(...p(path[k]),col,3.7)}glow(...p(path[j]),col,22)});
  line(27,668,124,668,'#ddd',3);say('250 kpc',142,677);say('+'+fmt(future20,3)+' Gyr',708,677,'#d7efff',24);
 });
 function report(){
  html('years20',stat('Time ahead',fmt(future20,3)+' billion years'));html('masslabel20',stat('Combined mass',fmt(mass20,2)+' trillion Suns'));
  html('compare20',a.map((r,i)=>{
   let q=tr.find(v=>v.sample===r.sample&&v.halo===r.halo&&v.quantity==='minimum_mass');
   return `<h3 style="color:${colors[i]}">${i?'Wu et al. · supergiants':'Sawala et al. · full sample'}</h3>`+stat('East / north · μas/yr',fmt(r.pmra)+' / '+fmt(r.pmdec))+stat('Radial / transverse',fmt(r.radial,1)+' / '+fmt(r.transverse,1)+' km/s')+stat('Mass threshold',fmt(r.floor_mass)+' trillion Suns')+(!far20?stat('Trial range · middle 68%',fmt(q.low)+' – '+fmt(q.high)+' trillion'):'')+stat('At selected mass',mass20>r.floor_mass?'Bound in model':'Unbound in model')+stat('Separation at slider',fmt(Math.hypot(...paths[i][Math.round(future20*40)]),1)+' kpc')
  }).join(''))
 }
 $('mass20').oninput=e=>{mass20=+e.target.value;paths=a.map(orbit);redraw();report()};$('era20').oninput=e=>{future20=+e.target.value;redraw();report()};report()
}
function ioView20(){
 let d=series20('signal'),a=rowObjects(d.days),h=rowObjects(d.eclipses);
 tab(menu16()+`<div class=ey>Solar System · JPL Horizons · 2026</div><h2>The journey of Io’s light</h2>
 <div class=row><button id=short20>Shortest delay</button><button id=long20>Longest delay</button><button id=today20>Dec 12</button></div>
 ${scopeCanvas('io20',850,684)}
 <input type=range id=date20 aria-label="Day of 2026" style="width:100%" min=0 max=364 step=1 value="${day20}">
 <p>Drag to rotate the orbits. The gold curve traces the 2026 portion of Jupiter’s orbit. The bright point between Io and Earth marks half the travel interval. Body sizes and the inset are enlarged.</p>
 ${scopeCanvas('lag20',850,220)}
 <p>One-way delay in minutes · January to December. Tap the curve to set the reception date.</p>`,
 `<div class=ey>Geocentric reception · midnight UTC</div><h2 id=stamp20></h2><div id=travel20></div>
 <p>Across the 365 samples, travel time changes by 17 minutes and 15 seconds. The same eclipse clock can appear to speed up or slow down simply because the distance changes.</p>
 <h3>Nearest modeled shadow crossing</h3><div id=shadow20></div>
 <p>These are the times of a geometric shadow-center approximation and its signal at Earth. Jupiter may hide the moon. Visibility, the solar disk and exact contact times are outside the model.</p>
 <p>The light-time calculation iterates Io’s emission position with Earth held at the reception instant. Its largest difference from Horizons is under 0.03 milliseconds. Both use JPL ephemerides.</p>
 <div class=row><button onclick="openField(12)">Moon orbits ↗</button><button onclick="openField(75)">Distant clocks ↗</button></div>`);
 let cv=$('io20'),pt=(r,k)=>['x','y','z'].map(s=>r[k+'_'+s]);
 let redraw=orbitDrag16(cv,proj=>{
  let {g,dot,line,say}=tenPlot(cv.id),P=x=>{let [u,v]=proj(x);return [418+60*u,327-60*v]},r=a[day20];
  for(let i=1;i<a.length;i++)for(let k of ['earth','jupiter'])line(...P(pt(a[i-1],k)),...P(pt(a[i],k)),k==='earth'?'#518ca8':amber20,2.5);
  let E=P(pt(r,'earth')),J=P(pt(r,'jupiter'));line(...J,...E,'#82e4f5',2.5);dot((E[0]+J[0])/2,(E[1]+J[1])/2,'white',5);
  for(let [q,c,t,b] of [[[418,327],'#ffdb82','Sun',12],[J,amber20,'Jupiter',13],[E,sea20,'Earth',6]]){
   let [x,y]=q,gr=g.createRadialGradient(x,y,0,x,y,b*3.4);gr.addColorStop(0,c+'bb');gr.addColorStop(1,c+'00');dot(x,y,gr,b*3.4);dot(x,y,c,b);say(t,x+14,y-11,c,21)
  }
  let X=700,Y=537;g.fillStyle='#0b192eee';g.fillRect(556,383,283,288);say('IO AT EMISSION',582,418,'#abcee7',19);
  let [u,v,z]=proj(pt(r,'io'));let drawIo=()=>dot(X+u/4200,Y-v/4200,'#ffec9a',6);
  if(z<0)drawIo();dot(X,Y,amber20,19);if(z>=0)drawIo();say('Jovian inset',588,650,'#87aacc',18);
  say(fmt(r.lag_s/60,2)+' light minutes',28,45,'#d7f5ff',25);line(32,629,92,629,'white',3);say('1 AU',105,638)
 });
 function update(i){
  day20=clamp(i,0,364);$('date20').value=day20;let r=a[day20];redraw();
  txt('stamp20',r.utc.slice(0,10));html('travel20',stat('Path length',fmt(r.au,5)+' AU')+stat('Travel time',fmt(r.lag_s,3)+' s')+stat('JPL check',fmt(r.jpl_s,3)+' s')+stat('Difference',fmt(r.residual_ms*1000,1)+' μs'));
  let e=h.reduce((x,y)=>Math.abs(x.jd_rx-r.jd_rx)<Math.abs(y.jd_rx-r.jd_rx)?x:y);
  html('shadow20',stat('At Io · UTC',e.emit_utc.slice(0,16).replace('T',' '))+stat('At Earth · UTC',e.rx_utc.slice(0,16).replace('T',' '))+stat('Travel time',fmt(e.lag_s,1)+' s')+stat('Change since prior crossing',e.extra_s==null?'—':fmt(e.extra_s)+' s'));
  let {dot,line,say}=tenPlot('lag20'),X=j=>64+760*j/364,Y=s=>177-(s/60-34)*8;
  for(let m of [35,40,45,50]){line(64,Y(m*60),824,Y(m*60),ink20);say(String(m),14,Y(m*60)+8)}
  for(let j=1;j<a.length;j++)line(X(j-1),Y(a[j-1].lag_s),X(j),Y(a[j].lag_s),sea20,3);
  line(X(day20),15,X(day20),185,'#fff7',2);dot(X(day20),Y(r.lag_s),amber20,7);say('JAN',64,211);say('DEC',770,211)
 }
 $('date20').oninput=e=>update(+e.target.value);$('short20').onclick=()=>update(7);$('long20').onclick=()=>update(213);$('today20').onclick=()=>update(345);
 $('lag20').onclick=e=>update(Math.round((e.offsetX*850/e.target.clientWidth-64)*364/760));update(day20)
}
function stretchView20(){
 let d=series20('stretch'),a=rowObjects(d.events),f=rowObjects(d.fits),s=a.find(r=>r.cid===sn20),colors=[amber20,sea20,violet20,'#84c5ff'];
 tab(menu16()+`<div class=ey>Dark Energy Survey · Type Ia supernovae</div><h2>When a month lasts two</h2>
 <div class=row>${button14('Measured widths','chart20=false;study(75)',!chart20)}${button14('3D survey','chart20=true;study(75)',chart20)}</div>
 ${scopeCanvas('cosclock20',870,712)}
 <p>${chart20?'Drag to rotate this Earth-centered sample. Distance is comoving. DES observed selected patches of sky. Blank space includes regions outside the survey.':'Tap an event. The white curve shows the predicted stretching with redshift. The points use published light-curve width fits.'}</p>
 <p>${colors.map((c,i)=>tag17(c,(i+1)+(i?' bands':' band'))).join(' ')}</p>
 <div class=row><button onclick="jump18('DES '+sn20)">All scales ↗</button><button onclick="openField(7)">Lensed supernova ↗</button><button onclick="openField(74)">Io’s clock ↗</button></div>`,
 `<div class=ey>DES object ID</div><h2>DES ${s.cid}</h2><select id=event20 style="width:100%" aria-label="Supernova"></select>
 ${stat('RA / Dec',fmt(s.ra,5)+'° / '+fmt(s.dec,5)+'°')+stat('Redshift',fmt(s.z,5))+stat('Lookback',fmt(s.gyr,3)+' billion years')+stat('Comoving distance',fmt(s.mpc,1)+' Mpc')+stat('Fitted width',fmt(s.width,3)+' ± '+fmt(s.error,3))+stat('Expected stretch',fmt(1+s.z,3)+'×')+stat('30 source days observed',fmt(30*(1+s.z),2)+' days')}
 <h3>Do the clocks agree?</h3>
 <p>Fit width = (1 + z)ᵇ across 1,504 supernovae. An expanding universe predicts b = 1. The uncertainties below include the formal fit errors only.</p>
 ${f.map(k=>stat(k.selection==='all'?'All events':k.selection==='3plus'?'At least three bands':k.selection+' band',fmt(k.exponent,4)+' ± '+fmt(k.formal_err,4))).join('')}
 <p>White et al. supplied the widths. We combined 4,587 usable band measurements, joined the sky positions and refit the exponent. Intrinsic variation and shared templates affect this test. The model predicts an interval on Earth for a hypothetical 30-day event.</p>`);
 function choose(i){sn20=+i;study(75)}
 select19('event20',[...a].sort((u,v)=>v.z-u.z).map(r=>[r.cid,'DES '+r.cid+' · z '+fmt(r.z,3)]),s.cid,choose);
 let cv=$('cosclock20'),pts=[];
 function pick(x,y){let v=pts.map(([u,w])=>Math.hypot(x-u,y-w));if(Math.min(...v)<48)choose(a[v.indexOf(Math.min(...v))].cid)}
 function draw(proj){
  let {g,line,dot,say}=tenPlot(cv.id),X=z=>93+630*z,Y=w=>614-(w-.7)*284;
  if(proj){
   for(let j=1;j<=4;j++){g.beginPath();for(let i=0;i<=100;i++){let [x,y]=proj([j*78*cos(i*pi/50),j*78*sin(i*pi/50),0]);g.lineTo(435+x,350-y)}g.strokeStyle='#395476';g.stroke()}
   dot(435,350,amber20,6);say('Earth',447,378);say('1 Gpc per ring',22,48);say('Galactic plane',659,676)
  }else{
   for(let j=0;j<6;j++){let x=X(j*.2);line(x,55,x,614);say(fmt(j*.2,1),x-8,647)}
   for(let j=0;j<4;j++){let y=Y(1+j*.5);line(93,y,815,y);say(fmt(1+j*.5,1)+'×',26,y+8)}
   say('Light-curve width',30,36,'#e1f6ff',22);say('Redshift',404,690);
  }
  pts=a.map(r=>{
   let x=X(r.z),y=Y(r.width);
   if(proj){let b=r.b*rad,l=r.l*rad,f=r.mpc*.078,[u,v]=proj([f*cos(b)*cos(l),f*cos(b)*sin(l),f*sin(b)]);x=435+u;y=350-v}
   dot(x,y,colors[r.bands-1]+'aa',proj?3.1:3.7);return [x,y]
  });
  if(!proj)line(X(0),Y(1),X(1.15),Y(2.15),'#fff',2.8);
  let [x,y]=pts[a.indexOf(s)];halo19(g,x,y,13,'#020814',7);halo19(g,x,y,13,'#fff',3);dot(x,y,'white',4)
 }
 if(chart20)orbitDrag16(cv,draw,pick);else{draw(null);cv.onclick=e=>pick(870*e.offsetX/cv.clientWidth,712*e.offsetY/cv.clientHeight)}
}
