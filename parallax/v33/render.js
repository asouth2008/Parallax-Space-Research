function size(){
 if(page)return;let v=$('view');W=v.clientWidth;H=v.clientHeight;px=Math.min(devicePixelRatio||1,1.7,Math.sqrt(2650000/(W*H)));for(let c of [sky,back]){c.width=Math.round(W*px);c.height=Math.round(H*px);c.getContext('2d').setTransform(px,0,0,px,0,0)}
 let small=narrow(),w=small?W:W-(innerWidth<920?270:320);
 CX=w*.5+(small?0:10);CY=H*.51;S=Math.min(w*.45,H*(small?.37:.405)/(active===0?Math.max(.65,sin(tilt)):1))/sizes[active];
 let seed=1267;function ran(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 bg.fillStyle='#040916';bg.fillRect(0,0,W,H);
 for(let i=0;i<55;i++){let x=ran()*W,y=H*(.15+.63*x/W+ran()*.44-.22),r=W*(.07+ran()*.26);let a=bg.createRadialGradient(x,y,0,x,y,r);a.addColorStop(0,i%3===0?'#19495b18':'#39395d13');a.addColorStop(1,'#14233c00');bg.fillStyle=a;bg.fillRect(x-r,y-r,2*r,2*r)}
 if(active===0)for(let j=0;j<Math.min(W*H/185,7500);j++){let x=ran()*W,y=ran()*H,s=.24+ran()**7*1.3;bg.globalAlpha=ran()*.75;bg.fillStyle=j%4?'#cee1ff':'#fbdab3';bg.fillRect(x,y,s,s)}
 bg.globalAlpha=1;queue()
}
function queue(){if(!frame&&page===0)frame=requestAnimationFrame(draw)}
function path(P,color,width=1){ctx.beginPath();for(let [x,y] of P)ctx.lineTo(x,y);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()}
function dot(x,y,r,c){ctx.fillStyle=c;ctx.beginPath();ctx.arc(x,y,r,0,pi*2);ctx.fill()}
function ring(x,y,r,c){ctx.strokeStyle=c;ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(x,y,r,0,pi*2);ctx.stroke()}
let busy=false,settle,warp=0,anchor=-1;
function working(){busy=true;clearTimeout(settle);settle=setTimeout(()=>{busy=false;queue()},130);queue()}
function draw(){if(active===6){frame=0;return draw28()}
 frame=0;ctx.clearRect(0,0,W,H);let solarMode=active===0,pick=points[chosen],slots=[],q0=project([0,0,0]);
 places=[];let small=narrow(),factor=clamp(S*31/410,.44,1.2)*Math.pow(zoom,.27);
 const radius=i=>[40,7,10,11,9,29,21,15,15][i]*factor;
 function text(x,y,s,col='#d6e4f3',always=false){
 if(x<8||y<16||x>W-10||y>H-8)return;
 ctx.font=(small?'11':'12')+'px system-ui';let w=ctx.measureText(s).width;
 x=clamp(x-w*.5,4,W-w-6);if(!always&&slots.some(b=>x<b[1]+5&&x+w>b[0]-5&&Math.abs(y-b[2])<17))return;
 slots.push([x,x+w,y]);ctx.lineWidth=3;ctx.strokeStyle='#050a16e5';ctx.strokeText(s,x,y);ctx.fillStyle=col;ctx.fillText(s,x,y)
 }
 if(solarMode){
  for(let i=1;i<9;i++)path(points[i].orbit.map(project),i===chosen?'#74dfc6a0':'#a1bcdf50',i===chosen?1.3:.8)
  if(beltMode)paintBelt(text,pick);let order=points.slice(0,9).map((o,i)=>[...project(o.p),i]).sort((a,b)=>b[2]-a[2]);
  for(let [x,y,d,i] of order){if(x<-130||x>W+130||y<-120||y>H+120)continue;
   let r=radius(i)*(beltMode?clamp(.26*zoom**.3,.17,.43):1);ball(ctx,i,x,y,r);places.push([x,y,i,r+5]);
   if(i===chosen)ring(x,y,r+6,'#86ead9');
  }
  if(flash)pulse();
  if(labels)for(let [x,y,i,r] of places.filter(a=>a[2]<9).sort((a,b)=>(b[2]===chosen)-(a[2]===chosen)))text(x,y+r+14,solar[i],i===chosen?'#83eed8':'#e1e8fa',i===chosen);
 }else{
  let half=active===2&&!worlds?8.2:0;
  for(let n of warp?[]:[.25,.5,.75,1]){
   let a=sizes[active]*n;
   path(Array.from({length:101},(_,i)=>project([half+a*cos(.02*pi*i),a*sin(.02*pi*i),0])),'#839bb835',.8)
  }
  if(warp&&Math.abs(tilt)<.01){path([[0,CY+pan[1]],[W,CY+pan[1]]],'#7296a8aa');text(155,CY+pan[1]-8,'Galactic plane · b = 0°');}
  let stride=busy?Math.max(1,Math.ceil(points.length/13500)):1;
  ctx.globalCompositeOperation=worlds||dwarfMode||active===2?'source-over':'lighter';
  for(let i=0;i<points.length;i+=stride){
   let e=points[i];if(active===1&&starMotion&&e.vx==null)continue;
   if(warp){let r=Math.hypot(e.p[0]-8.2,e.p[1]);if(!e.period||r<13||r>=18)continue}
   let [x,y,d]=project(e.p);
   if(x<0||x>W||y<0||y>H)continue;
   let q=candleMode?(e.sibling!=null?3.2:1.75):dwarfMode?(e.anchor?2.6:1.7):worlds?(e.number>1?1.38:.94):diskMode?3.4:active===1?clamp(2.85-(e.mag??14)*.12,.64,2.8):active===3?3:active===2?1.35:1.02;
   let col=active===1&&accelView?(e.rv_flag?'#ff918aff':e.anom?.chi2>=11.8?'#ffcf76ff':e.anom?'#71ebf8c8':'#53638542'):candleMode?(e.sibling!=null?'#fff3afef':e.time>8?'#ff956ee6':e.time>3?'#e4aefeee':'#81dfedc6'):dwarfMode?(e.anchor?'#ffeea0ee':e.confirmed_galaxy?'#91c9efbd':'#ed9d717d'):worlds?(e.number>1?'#ffc381c9':'#85c9f080'):diskMode?(e.picture?'#83efceee':'#ffd299d0'):warp?(e.p[1]>0?'#85ece1e0':'#f8bc79e0'):active===1?e.col==null?'#b2d1ff95':e.col>2?'#feb580c3':'#bddfffcc':active===2?(e.period?'#efb981a3':'#7adce7d0'):active===3?'#eac89ed9':active===4?'#b5d9ee90':e.name.startsWith('goods')?'#71dac6bd':e.z>4?'#fcaf7299':'#bdb6ff95';
   if(e.gc12){q=3.6;col='#96f4d8'}
   if(active===1&&lightMode){let inside=e.d*3.261563777<=shellYears;col=inside?(e.host?'#ffc174':'#63e8dd'):'#596e965b';q=inside?(e.host?3:1.6):.8}
   if(dwarfMode&&gravMode){let t=gravityDB().gal.get(e.key);if(t){q=3.5;col=t.mass_light>=100?'#f6bf75':'#7fe6da'}else{q=1;col='#6382a348'}}
   if(active===1&&accelView)q=e.rv_flag?4.4:e.anom?.chi2>=11.8?2.85:e.anom?1.5:.7;
   if(active===3||q>1.9){dot(x,y,q*3,col.slice(0,7)+'21');dot(x,y,q,col)}
   else{ctx.fillStyle=col;ctx.fillRect(x,y,q*1.35,q*1.35)}
   places.push([x,y,i,q+4])
  }
  ctx.globalCompositeOperation='source-over';dot(q0[0],q0[1],3.5,'#ffce81');
  if(active===1&&lightMode)drawSphereTen();
  if(active===2&&!warp&&!worlds){let crab=points[points.length-1];if(crab.name==='Crab Nebula'){let [px,py]=project(crab.p);ring(px,py,5,'#ffc887');if(labels&&pick!==crab)text(px,py-14,'Crab Nebula','#ffc887')}let gc=project([8.2,0,0]);dot(gc[0],gc[1],5,'#f9bb79');if(labels)text(gc[0],gc[1]+19,'Galactic center')}
  if(active===2&&!worlds&&!warp&&trackRay){drawRay();let t=trackRay,p=project([10*cos(t.gal_b*rad)*cos(t.gal_l*rad),10*cos(t.gal_b*rad)*sin(t.gal_l*rad),10*sin(t.gal_b*rad)]);text(p[0],p[1]-13,"COSMOS · direction","#ffc785",true)}
  let [x,y]=project(pick.p);
  if(active===1&&year&&pick.vx!=null){let k=year*1.022712165e-6,o=project(pick.p.map((p,j)=>p-k*[pick.vx,pick.vy,pick.vz][j]));path([o,[x,y]],'#ffce81',2);ring(o[0],o[1],4,'#ffce81');if(pick.baseV){let alt=project(pick.p.map((p,j)=>p+k*(pick.baseV[j+1]-[pick.vx,pick.vy,pick.vz][j])));path([o,alt],'#ff8c98',1.4);ring(alt[0],alt[1],6,'#ff8c98')}}
  dot(x,y,3.5,'#a7fff0');ring(x,y,10,'#75eed6');
  if(labels){text(x,y-17,pick.name,'#93f4db',true);text(q0[0],q0[1]+19,active<=3?'Sun':'Observer','#fed596');
   if(diskMode){for(let e of points)if(e.picture&&pick!==e){let [u,v]=project(e.p);text(u,v-10,e.name)}}
   if(active<=3&&!warp){
   let group=active===3?['Andromeda','Triangulum','IC 1613','NGC 3109','NGC 55','Sextans A','LMC','WLM','NGC 6822','IC 10']:[],
    target=active===1?points.slice(0,34):active===2?points.filter((e,i)=>worlds?(e.d>.55&&i%633===0):i%148===0):points.filter(e=>group.includes(e.name));
   for(let e of target){if(e===pick||active===1&&(e.name.startsWith('CNS5')||starMotion&&e.vx==null))continue;let q=project(e.p);text(q[0],q[1]-9,e.name)}
   }
  }
 }
 if(anchor>=0&&anchor!==chosen){let a=project(points[anchor].p),b=project(pick.p);ctx.setLineDash([4,4]);path([a,b],'#ffca80cc',1.6);ctx.setLineDash([]);ring(a[0],a[1],9,'#ffca80')}
 if((!solarMode||linear)&&!(warp&&Math.abs(tilt)>.01)){
 let opt=96/(zoom*S),pow=10**Math.floor(Math.log10(opt)),a=[1,2,5,10].map(q=>q*pow).filter(q=>q<=opt).at(-1);
 let x=small?W-112:22,y=small?H-102:H-86;path([[x,y-4],[x,y],[x+a*S*zoom,y],[x+a*S*zoom,y-4]],'#bccbddaa');ctx.fillStyle='#b8cadd';ctx.font='11px system-ui';ctx.fillText(fmt(a,4)+' '+units[active],x,y-9)
 }
}
function stop(){playing=false;clearInterval(timer);if($('play'))txt('play','▶')}
let timer;
function clock(){
 let s=active===0?'<button id=play aria-label="Run planetary clock">▶</button><input id=date aria-label="Orbit date" type=date min="1800-01-01" max="2050-12-31" value="'+day+'"><button id=linear>'+(linear?'Linear AU':'Log spacing')+'</button>':active===1?'<input type=range min=-100000 max=100000 step=1 value="'+year+'" id=epoch aria-label="Years from catalog epoch"><span id=yrs>+0 yr</span><button id=moving>3D speeds</button>':'';
 if(active===1)s='<button id=showShell onclick="lightToggle()">Light sphere</button>'+s;
 if(active===4)s='<button onclick="openField(21)">SN hosts</button><button onclick="scale(4,true)" class="'+(diskMode?'on':'')+'">175 rotation curves</button><button onclick="scale(4)">2MASS survey</button>';
 if(active===1)s+='<button onclick="let k=points.findIndex(z=>z.id==5844);choose(k);pass()">Ross 248</button><button onclick="lookBack(4449)">Photo plates</button><button onclick="nearbyView(5362,true)">0.57 pc pass</button><button id=accelView onclick="highlightMotion()">Acceleration</button><button onclick="openBinary(5217)">Binaries</button>';
 if(active===5)s='<button onclick="openField(7)">Refsdal</button><button onclick="openField(6)">Lens test</button>';
 if(active===5)s+='<button class="'+(candleMode?'on':'')+'" onclick="scale(5,'+(!candleMode)+')">'+(candleMode?'Deep universe':'Supernovae')+'</button><button onclick="openField(22)">Distances</button>';
 if(active===0)s+='<button class="'+(beltMode?'on':'')+'" onclick="scale(0,'+(!beltMode)+')">'+(beltMode?'Planets only':'Small bodies')+'</button>';
 if(active===0&&!beltMode)s+='<button onclick="openPlanets(&quot;TRAPPIST-1&quot;)">Exoplanets</button>';
 if(showGaia)s='<button onclick="scale(2)">Milky Way</button><button onclick="openGaia(points[chosen].name)">Gaia record</button>';
 else if(active===2)s=worlds?'<button onclick="scale(2)">Milky Way</button><button onclick="openPlanets(points[chosen].name)">Explore system</button>':'<button onclick="scale(2,true)">Planet hosts</button><button onclick="scale(2,2)">Gaia DR4</button>'+'<button onclick="edge(1)">Edge-on warp</button><button onclick="edge(4)">4× height</button>';
 if(active===3)s='<button onclick="openField(19)">SN 1987A</button><button onclick="scale(3,'+(!dwarfMode)+')">'+(dwarfMode?'Local Group':'Local volume · 940')+'</button><button onclick="toM31()">Andromeda →</button>';
 if([0,1,2,5].includes(active))s+='<button id=starWatch onclick="openField(30)">Star tracks</button>';if(active===3)s+='<button onclick="gravityMap()">Dwarf gravity</button>';
 if(active===5)s+='<button onclick="openField(37)">Roman + Webb</button><button onclick="openField(36)">Webb spectra</button><button onclick="openField(35)">Hydrogen lines</button>';if(active===3||active===4)s+='<button onclick="openField(34)">Galaxy gravity</button>';
 if(active===0&&!beltMode)s+='<button onclick="shadow12(&quot;moon&quot;,&quot;Pandora&quot;)">Eclipses</button>';
 if(active===2&&!worlds)s='<button class=on onclick="openField(39)">Halo orbits</button>'+s;
 if(active===5)s='<button class=on onclick="openField(40)">Galaxy colors</button>'+s;
 if(active===1&&lightMode)s='<button id=showShell class=on onclick="lightToggle()">Exit sphere</button><input type=range min=1 max=83 value="'+shellYears+'" id=shellRange aria-label="Light-years from Sun"><span id=shellRead></span><button onclick="openPlanets(&quot;Proxima Cen&quot;)">Proxima planets</button>';
 s+='<button class=on onclick="openField(42)">One sky ↗</button><button class=on onclick="openField(55)">Light clock ↗</button><button onclick="openField(51)">Local volume ↗</button><button onclick="openField(46)">Roman supernova ↗</button>';s+='<button class=on id=joinSky onclick="openField(28)">Connected sky ↗</button>';html('timebox',s);$('timebox').hidden=!s;
 if(!active){
  $('date').onchange=()=>{if($('date').value&&$('date').validity.valid){day=$('date').value;orbits();choose(chosen)}};
  $('linear').onclick=()=>{linear=!linear;txt('linear',linear?'Linear AU':'Log spacing');queue()};
  $('play').onclick=()=>{if(playing)return stop();playing=true;txt('play','Ⅱ');timer=setInterval(()=>{let next=new Date(Date.parse(day)+rate*864e5).toISOString().slice(0,10);if(next>'2050-12-31')return stop();day=$('date').value=next;orbits();choose(chosen)},125)}
 }else if(active===1&&lightMode){$('shellRange').oninput=e=>{shellYears=+e.target.value;refreshShell()};refreshShell()
 }else if(active===1){
  $('epoch').oninput=e=>{year=+e.target.value;txt('yrs',(year>=0?'+':'')+year+' yr');for(let r of points)r.p=coords(r);choose(chosen)};
  $('moving').onclick=e=>{if(accelView)highlightMotion();starMotion=!starMotion;e.target.classList.toggle('on',starMotion);if(starMotion&&points[chosen].vx==null)choose(0);txt('caption',starMotion?'3,048 sources with measured space velocity. The slider adds years to each reference epoch.':subs[1]);queue()}
 }
}
function home(){if(active===6){pan=[0,0];zoom=1;az=scene28===3&&view29===1?0:scene28===3?-2.2911:scene28===2?.49:-.68;tilt=scene28===3&&view29===1?0:scene28===3?.39876:scene28===2?.82:.51;queue();return}if(warp){warp=0;txt('caption',subs[active]);clock()}zoom=1;az=[-.82,-.5,.45,-.64,-.32,-.35][active];tilt=[.62,.68,.88,.63,1.02,.7][active];pan=[0,0];if(active===2&&!worlds){pan=[-S*5.6,S*2.4]}queue()}
function edge(k){
 warp=k;az=-pi/2;tilt=0;zoom=1;pan=[0,0];anchor=-1;
 let j=points.findIndex(e=>{let r=Math.hypot(e.p[0]-8.2,e.p[1]);return e.period&&r>=13&&r<18&&Math.abs(e.p[1])>5});choose(j);size();
 txt('caption','790 Cepheids · 13–18 kpc from the center · vertical scale '+k+'×. Amber median −684 pc, teal +318 pc. Drag to rotate.')}
function scale(i,disksOnly=false){$('space').classList.toggle('linked',i===6);$('search').placeholder='Find an object on this scale';txt('toggle','Inspect');$('search').value='';html('hits','');$('readout').hidden=true;lightMode=false;trackRay=null;gravMode=false;beltMode=i===0&&!!disksOnly;candleMode=i===5&&!!disksOnly;sizes[5]=candleMode?5.8:10.5;dwarfMode=i===3&&disksOnly;sizes[3]=dwarfMode?13000:2600;anchor=-1;warp=0;showGaia=i===2&&disksOnly===2;worlds=i===2&&!!disksOnly;sizes[2]=worlds?2.5:19;diskMode=i===4&&disksOnly;sizes[4]=diskMode?134:290;
 stop();accelView=false;active=i;year=0;starMotion=false;linear=false;
 if(i===6)return enter28();$('timebox').classList.remove('bar29');if(!i)orbits();else if(candleMode)points=getSN().events.map(v=>({...v,p:coords(v)}));else if(showGaia){points=getGaia().filter(r=>r.d).map(r=>({...r,p:coords(r),number:r.archive_host?2:1}))}else{let t=load(dwarfMode?'dwarfs':worlds?'hosts':diskMode?'spirals':keys[i]);points=t.data.map(row=>{let a={};t.columns.forEach((c,j)=>a[c]=row[j]);a.p=coords(a);return a})}
 if(i===2&&!worlds)points.splice(points.length-1,0,...halo12().items.slice(0,-1).map(v=>({...v,gc12:true,p:coords(v)})));
 if(i===5&&!candleMode)points.push(...skyRows('COSMOS').map(x=>({...x,p:coords(x)})));
 txt('range','0'+(i+1)+'   /   06     ·     '+(dwarfMode?'940 entries':showGaia?'7,812 entries':worlds?'4,840 systems':diskMode?'175 galaxies':counts[i]));txt('title',dwarfMode?'Local volume':showGaia?'Gaia DR4':worlds?'Planet hosts':diskMode?'Galaxy rotation':names[i]);txt('caption',dwarfMode?'Blue marks galaxies, orange uncertain classifications and gold the 32 Andromeda distance tracers. Zoom out for the outskirts.':showGaia?'Gold marks sources linked to known planet hosts. Select a point for its candidate record.':worlds?'Positions with catalog distances. Rings every 625 pc from the Sun. Zoom out to find more distant stars.':diskMode?'Select a galaxy to inspect its measured speeds and compare with predictions from stars and gas.':subs[i]);$('right').classList.remove('open');
 [...$('scales').children].forEach((e,j)=>e.classList.toggle('on',i===j));
 clock();chosen=dwarfMode?points.findIndex(r=>r.key==='ngc_0147'):showGaia?points.findIndex(r=>r.name===gaiaFocus):worlds?points.findIndex(r=>r.name==='KOI-351'):i===0?5:i===3?points.findIndex(r=>r.name==='Andromeda'):i===5?points.findIndex(r=>r.name==='goods-s-mediumjwst_132638'):i===4?(diskMode?points.findIndex(r=>r.name==='NGC3198'):7000):i===2?130:0;
 if(beltMode){linear=true;chosen=9;txt('title','Small bodies');txt('range','01 / 06   ·   2,810 orbits');txt('caption','Drag to tilt the asteroid belt. Search for Pluto, Eris or Sedna and choose Frame orbit.')}
 if(candleMode){chosen=points.length-1;txt('range','06 / 06   ·   1,533 sky and time groups');txt('title','Type Ia supernovae');txt('caption','Lookback time in billions of years. Blue below 3, violet 3 to 8, coral above 8. Sky coverage follows the surveys.')}
 if(i===1)connectBinary();size();home();if(beltMode){zoom=5;tilt=1.1}choose(Math.max(0,chosen))
}
function nearest(x,y){if(active===6&&scene28===0){for(let [a,b,n,i] of hit28)if(x>=a-3&&x<=a+n&&y>=b-16&&y<=b+18)return i;for(let [a,b,i] of places.slice(0,17))if(i<17&&Math.hypot(a-x,b-y)<12)return i}let d=Infinity,k=-1;for(let [u,v,i,r] of places){let q=Math.hypot(x-u,y-v);if(q<Math.max(14,r)&&q<d){k=i;d=q}}return k}
function drag(canvas,tool,hit,magnify,hover){
 let pts=new Map(),dist=0,far=false,first=[];
 const separation=()=>{let [a,b]=pts.values();return Math.hypot(a[0]-b[0],a[1]-b[1])};
 canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size===1){far=false;first=[e.clientX,e.clientY]}else{far=true;dist=separation()}};
 canvas.onpointermove=e=>{let prev=pts.get(e.pointerId);if(!prev){if(hover)hover(e);return}pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size===2){let q=separation();magnify(q/Math.max(1,dist));dist=q;return}if(Math.hypot(e.clientX-first[0],e.clientY-first[1])>4)far=true;
 if(far)tool(e.clientX-prev[0],e.clientY-prev[1],e.shiftKey)};
 canvas.onpointerup=e=>{pts.delete(e.pointerId);if(!far)hit(e.offsetX,e.offsetY)};
 canvas.onpointercancel=e=>pts.delete(e.pointerId);
 canvas.onwheel=e=>{e.preventDefault();magnify(Math.exp(clamp(-e.deltaY*.0016,-.35,.35)))}
}
function inspect(i){if(active===6)return choose28(i);if(i<0)return;choose(i);if(narrow())$('right').classList.add('open')}
function zoomBy(f){let old=zoom;zoom=clamp(old*f,beltMode?.014:.22,active===0?80:300);pan=pan.map(t=>t*zoom/old);working()}
drag(sky,(x,y,shift)=>{if(shift||active===6&&scene28===3&&([0,4,5,6,7,8,10,11,12,14,15,16,18,19,20].includes(view29)||view29===17&&face33!==3||view29===13&&waveView32!==3||view29===9&&eye31!==3)||active===6&&![0,3].includes(scene28)&&!(scene28===2&&image28==='space')){pan[0]+=x;pan[1]+=y}else{az+=x*.007;tilt=clamp(tilt+y*.007,-1.56,1.56)}working()},(x,y)=>inspect(nearest(x,y)),zoomBy,e=>{
 if(narrow()||points.length>20000)return;
 let i=nearest(e.offsetX,e.offsetY),el=$('readout');el.hidden=i<0;if(i>=0){el.textContent=i>=200000?data29().disk.points[i-200000][0]:points[i].name;el.style.left=(e.offsetX+12)+'px';el.style.top=(e.offsetY+13)+'px'}
});
sky.onpointerleave=()=>$('readout').hidden=true;
sky.onkeydown=e=>{if(e.key.startsWith('Arrow')){e.preventDefault();az+=e.key==='ArrowRight'?.09:e.key==='ArrowLeft'?-.09:0;tilt=clamp(tilt+(e.key==='ArrowUp'?.09:e.key==='ArrowDown'?-.09:0),-1.56,1.56);working()}};
$('plus').onclick=()=>zoomBy(1.36);$('minus').onclick=()=>zoomBy(1/1.36);$('reset').onclick=()=>{anchor=-1;home();size();if(active!==6)choose(chosen)};
$('labels').onclick=()=>{labels=!labels;$('labels').classList.toggle('on',labels);queue()};$('labels').classList.add('on');
$('toggle').onclick=()=>$('right').classList.toggle('open');$('hide').onclick=()=>$('right').classList.remove('open');
$('search').oninput=e=>{let q=e.target.value.toLowerCase().trim(),b=[];if(q)for(let [i,v] of points.entries()){if((v.name+' '+(v.id||'')+' '+(v.pairName||'')).toLowerCase().includes(q)&&(!starMotion||v.vx!=null)&&visible(v))b.push('<button onclick="choose('+i+',true)">'+v.name+'</button>');if(b.length===6)break}html('hits',b.join('')||(q?'<small>No match on this scale</small>':''))};
$('search').onkeydown=e=>{if(e.key==='Enter')$('hits').querySelector('button')?.click()};
html('scales',names.map((n,i)=>'<button onclick="scale('+i+')"><span>0'+(i+1)+' &nbsp; / &nbsp; '+units[i]+'</span>'+n+'</button>').join(''));
$('scales').insertAdjacentHTML('beforeend','<button id=paths28 onclick="nav28(0)"><span>3D / TIME</span>Light paths</button>');
function resize(){$('hide').hidden=!narrow();size()}window.addEventListener('resize',resize);document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
