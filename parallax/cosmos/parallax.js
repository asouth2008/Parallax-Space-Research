// Plate centers use a north-positive image grid. HMI positions use raster coordinates.
const plateNames=[4449,723,2674,3591,2914,1304,5688,5217,5218];
let plateStar=4449;
function lookBack(id){plateStar=+id;openField(25)}
function nearbyView(id,fly=false){go(0);scale(1);choose(points.findIndex(v=>v.id==id),true);if(fly)pass();else if(narrow())$('right').classList.add('open')}
function travelNote(r){
 let s='';
 if(plateNames.includes(+r.id))s+='<button onclick="lookBack('+r.id+')">Compare photo plates →</button> ';
 if(r.filled)s+=stat('Gaia DR3 speed error','± '+fmt(r.radial_velocity_error,3)+' km/s');
 if(r.rv_flag)s+='<p class=warn>Radial speeds differ by over 10 km/s. '+(r.baseV?'Fitted speed active. The coral ring marks the original projection.':'The map retains the earlier value.')+'</p>';
 if(r.id==5362)s+='<p>Separate Gaia fits give 0.569 pc in 82,571 yr (DR3) and 0.568 pc in 82,442 yr (DR4). <a href="https://bailer-jones.www3.mpia.de/stellar_encounters_gdr3/stellar_encounters_gdr3.pdf">Published orbit 16</a> reaches 0.568 pc. These share observations.</p>';
 if(r.light_shift_as!=null)s+='<details><summary>Motion during light travel</summary>'+stat('Light travel at catalog distance',fmt(r.light_yr,3)+' yr')+stat('Across the sky',fmt(r.tangential_kms,2)+' km/s')+stat('Estimated angular shift',fmt(r.light_shift_as,2)+'″')+stat('Perspective drift',fmt(r.perspective_m_s_yr,3)+' m/s per yr')+'<p>Proper motion × light travel time estimates how far the source moves while its light reaches us. This is a projection from the catalog epoch. Changing sightline alone can change the radial speed.</p></details>';
 return s
}
function epochLab(){
 const d=load('astrometry'),id=plateStar,field=load('blink'+(id===5218?5217:id)),f=field.frames,first=f[0],select=f.findIndex(v=>v.key==='st1');
 let n=select>0?select:f.length-1,blink=false,guide=true,which=0,zoomed=false,handle,cut=7;
 let t=load('near'),row=t.data.find(v=>v[t.columns.indexOf('id')]==id),r=Object.fromEntries(t.columns.map((k,i)=>[k,row[i]]));
 const images=f.map(v=>{let m=new Image();m.src=v.image;return m});
 tab('<div class=row><select id=plateStar aria-label="Nearby star">'+plateNames.map(k=>opt(k,d.names[k])).join('')+'</select><select id=pairDate aria-label="Second exposure">'+f.slice(1).map((v,j)=>opt(j+1,first.date.slice(0,4)+' → '+v.date)).join('')+'</select><button id=blinkMode>Blink plates</button></div><div style="position:relative;max-width: min(60vh,632px);margin:auto"><canvas id=oldSky aria-label="Dated survey plates" style="width:100%;display:block;border-radius:10px" width=632 height=632></canvas><div style="position:absolute;left:9px;top:8px;padding:5px 9px;background:#07101de8;border-radius:6px;font:13px monospace" id=plateDate></div></div><div class=row style="justify-content:center"><button id=oldPlate></button><button id=newPlate></button><button id=plateGuides class=on>Markers</button><button id=plateZoom>Follow 2×</button></div><small>North ↑ &nbsp; East ← &nbsp; · &nbsp; Gold cross marks the prediction. The ring marks the nearest detection in cyan or a rejected one in coral. The dotted line joins predictions.</small>','');
 const cv=$('oldSky'),g=cv.getContext('2d');
 function pos(j){return d.positions.find(o=>o.id===id&&o.key===f[j].key&&o.threshold===cut)}
 function draw(){
  if($('oldSky')!==cv)return;
  const j=which?n:0,a=pos(j),x=a.px+.5,y=631.5-a.py,z=zoomed?2:1;
  txt('plateDate',f[j].date+'  ·  '+fmt(632*field.scale/60/z,1)+'′');
  $('oldPlate').classList.toggle('on',!which);$('newPlate').classList.toggle('on',!!which);
  let m=images[j];if(!m.naturalWidth){m.onload=draw;return}
  let dx=clamp(316-z*x,632*(1-z),0),dy=clamp(316-z*y,632*(1-z),0);
  g.save();g.translate(dx,dy);g.scale(z,z);g.save();g.translate(0,632);g.scale(1,-1);g.drawImage(m,0,0);g.restore();
  if(guide){
   let s=pos(0),e=pos(n);g.shadowColor='#000';g.shadowBlur=3;g.strokeStyle='#ffcf82';g.lineWidth=2/z;g.setLineDash([4,6]);g.beginPath();g.moveTo(s.px+.5,631.5-s.py);g.lineTo(e.px+.5,631.5-e.py);g.stroke();g.setLineDash([]);
   g.beginPath();g.moveTo(x-8/z,y);g.lineTo(x+8/z,y);g.moveTo(x,y-8/z);g.lineTo(x,y+8/z);g.stroke();
   g.strokeStyle=a.accepted?'#65fff6':'#ff856e';g.beginPath();g.arc(a.x+.5,631.5-a.y,19/z,0,pi*2);g.stroke()
  }
  g.restore()
 }
 function info(){
  let p=d.pairs.find(o=>o.id===id&&o.late===f[n].key&&o.threshold===cut),ok=!!p.accepted,flags=id===5217||id===5218;
  txt('oldPlate',first.date.slice(0,4));txt('newPlate',f[n].date.slice(0,4));
  html('rhs','<div class=ey>Digitized Sky Survey &nbsp; / &nbsp; '+fmt(p.baseline,2)+' years</div><h2>'+d.names[id]+'</h2>'+stat('Plate motion',ok?fmt(p.rate,3)+'″ / yr':'Rejected')+stat('Predicted over same dates',fmt(p.predicted,3)+'″ / yr')+(ok?stat('On the sky',fmt(Math.hypot(p.west,p.north)/60,3)+' arcmin')+stat('Vector difference',fmt(p.offset,2)+'″'):'')+stat('Registration stars',fmt(p.n))+'<div class=row><label for=plateCut>Detection cutoff</label><select id=plateCut>'+[4,7,12].map(k=>opt(k,k+' σ')).join('')+'</select></div><p>'+(flags?'The images blend both stars of 61 Cygni. A shared detection cannot measure either star reliably.':!ok?'A detection lies too far from the predicted location or the field has too few matches. Try another date or cutoff.':'Searches start at the catalog predictions. Change the cutoff to test how saturation, crowding and differences between filters shift the centers.')+'</p><details id=fieldShift><summary>Could unrelated stars match?</summary><p>Slide the predicted path to 10,000 other locations on these plates. Keep its direction and length.</p>'+stat('Both ends within 8″',fmt(p.both8)+' / 10,000')+stat('Also within 2″ in motion',fmt(p.both8_vec2)+' / 10,000')+stat('Target passes both tests',ok&&p.offset<=2?'Yes':'No')+'<p>These positions share the same sky and can overlap. The counts measure confusion in this field. They cannot give the probability that this star is a false match.</p></details><div class=ey style="margin-top:15px">During the journey of the light</div>'+stat('Travel time at reference epoch',fmt(r.light_yr,2)+' years')+stat('Estimated motion in that time',fmt(r.light_shift_as,2)+'″')+'<p>At '+fmt(r.pm/1000,3)+'″ per year, the star keeps moving as its light travels. The estimate assumes constant angular speed. The late plate shows the star as it was when that light left.</p><div class=row>'+(flags?'<button onclick="openBinary(5217)">Measure diffraction spikes</button>':'')+'<button id=intoMap>Find in 3D →</button><button onclick="nearbyView(5362,true)">0.57 pc encounter</button></div><small>STScI / DSS · Palomar and UK Schmidt plates. Date precision is one day. Both endpoints must be within 8″ and have at least five field matches. Photographic brightness varies by passband.</small>');
  $('plateCut').value=cut;$('plateCut').onchange=e=>{cut=+e.target.value;info();draw()};$('intoMap').onclick=()=>nearbyView(id)
 }
 function halt(){clearInterval(handle);blink=false;if($('oldSky')===cv)txt('blinkMode','Blink plates')}
 $('blinkMode').onclick=()=>{if(blink)return halt();blink=true;txt('blinkMode','Ⅱ Pause');handle=setInterval(()=>{if(page!==1||document.hidden||$('oldSky')!==cv)return halt();which=1-which;draw()},950)};
 $('oldPlate').onclick=()=>{halt();which=0;draw()};$('newPlate').onclick=()=>{halt();which=1;draw()};
 $('plateGuides').onclick=e=>{guide=!guide;e.target.classList.toggle('on',guide);draw()};
 $('plateZoom').onclick=e=>{zoomed=!zoomed;e.target.classList.toggle('on',zoomed);draw()};
 $('plateStar').value=id;$('plateStar').onchange=e=>{halt();plateStar=+e.target.value;epochLab()};
 $('pairDate').value=n;$('pairDate').onchange=e=>{n=+e.target.value;which=1;info();draw()};info();draw()
}
function coreTest(){
 const {measurements:M,tiles:T}=load('coretests'),orig=load('solarchecks').scores.filter(r=>r.cut===.62),dates=[...new Set(M.map(v=>v.stamp))];
 let i=4,track='Dec A',threshold=.35,marks=true,serial=0;
 tab('<div class=row><select id=coreTrack aria-label="Spot"><option value="Dec A">Spot A</option><option value="Dec B">Spot B</option></select><label for=coreCut>Cutoff</label><select id=coreCut>'+[35,45,55].map(k=>opt(k,k+'%')).join('')+'</select><button class=on id=coreMarks>Markers</button></div><div class="line"><b id=coreDate></b><small id=coreSet></small></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:14px 0">'+[1,4].map(s=>'<div style="min-width:0"><div class=ey>'+fmt(1024*s)+' px</div><canvas id=core'+s+' width=500 height=370 style="border-radius:8px;width:100%"></canvas><small id=coreStatus'+s+'></small></div>').join('')+'</div><div class=row><button id=corePrev aria-label="Earlier image">←</button><input type=range id=coreTime min=0 max=12 value=4 aria-label="Solar exposure" style="flex:1"><button id=coreNext aria-label="Later image">→</button></div><div id=trailGrid></div><p><b style="color:#ffd293">+</b> Prediction &nbsp; · &nbsp; <b style="color:#61eee9">○</b> Unique match &nbsp; · &nbsp; <b style="color:#ff9a87">○</b> Nearest when ambiguous or outside the dashed radius. Both crops cover the same area. Distances use the smaller image’s pixels.</p><button onclick="openField(23)">← Solar rotation</button>','');
 function update(){
  let stamp=dates[i],subset=M.find(a=>a.stamp===stamp).subset,seq=++serial;
  let hh=x=>x.slice(9,11)+':'+x.slice(11,13);
  txt('coreDate',stamp.slice(6,8)+' Dec 2026 · '+hh(stamp)+':'+stamp.slice(-2)+' UTC');txt('coreSet',subset==='check'?'Check frame':'Initial frame');$('coreTime').value=i;
  $('corePrev').disabled=i===0;$('coreNext').disabled=i===12;
  const get=(date,s,k=threshold)=>M.find(v=>v.track===track&&v.stamp===date&&v.scale===s&&v.threshold===k);
  for(let s of [1,4]){
   let m=get(stamp,s),tile=T.find(t=>t.track===track&&t.stamp===stamp&&t.scale===s),img=new Image(),cv=$('core'+s),g=cv.getContext('2d');
   txt('coreStatus'+s,m.unique?'Unique · '+fmt(m.separation,2)+' px':m.inside?m.inside+' candidates':'No match');
   img.onload=()=>{
    if(serial!==seq)return;
    g.save();g.imageSmoothingEnabled=s===4;g.drawImage(img,0,0,500,370);
    const X=v=>((v+.5)*s-tile.x0)*10/s,Y=v=>((v+.5)*s-tile.y0)*10/s;
    if(marks){
     let x=X(m.pred_x),y=Y(m.pred_y);g.lineWidth=3;g.shadowColor='#000';g.shadowBlur=4;g.strokeStyle='#ffd17e';g.setLineDash([6,6]);g.beginPath();g.arc(x,y,70,0,2*pi);g.stroke();g.setLineDash([]);g.beginPath();g.moveTo(x-10,y);g.lineTo(x+10,y);g.moveTo(x,y-10);g.lineTo(x,y+10);g.stroke();
     if(m.x!=null){g.strokeStyle=m.unique?'#4cfff5':'#ff8974';g.beginPath();g.arc(X(m.x),Y(m.y),11,0,pi*2);g.stroke()}
    }
    g.restore()
   };img.src=tile.png
  }
  let o=orig.find(r=>r.stamp===stamp&&r.track===track),old=orig.filter(r=>r.track===track&&r.status==='matched').length;
  let small=(s,k)=>M.filter(v=>v.track===track&&v.subset==='check'&&v.threshold===k&&v.scale===s&&v.unique).length;
  html('trailGrid','<div class=ey>Unique matches by time &nbsp; / &nbsp; 1,024 above · 4,096 below</div><div style="display:grid;grid-template-columns:repeat(13,1fr);gap:2px;margin-top:9px">'+dates.map((v,j)=>'<button aria-label="'+hh(v)+' UTC" data-time="'+j+'" style="padding:3px 1px;font-size:11px;line-height:1.5;border-color:'+(j===i?'#f7d498':'transparent')+'">'+hh(v).slice(0,2)+[1,4].map(s=>'<span style="display:block;height:9px;border-radius:2px;margin:3px;background:'+(get(v,s).unique?'#6fdfd6':get(v,s).inside?'#ebac72':'#794f62')+'"></span>').join('')+'</button>').join('')+'</div><small>UTC hour &nbsp; · &nbsp; Teal unique · Orange multiple · Plum absent</small>');
  document.querySelectorAll('[data-time]').forEach(b=>b.onclick=()=>{i=+b.dataset.time;update()});
  html('rhs','<div class=ey>NASA SDO / HMI &nbsp; · &nbsp; 13 paired images</div><h2>Tracking spot '+track.at(-1)+'</h2>'+stat('Prediction on small image',fmt(get(stamp,1).pred_x,1)+' , '+fmt(get(stamp,1).pred_y,1))+stat('Original method · five initial frames',old+' / 5 unique')+(o?stat('Original method · this frame',o.status+(o.status==='matched'?' · '+fmt(o.miss,2)+' px':'')):'')+'<p>'+(track==='Dec A'?'Two dark cores sit close together. A brighter cutoff can join them, pulling the center north of the prediction. Compare 35% and 55% and step across midnight.':'This smaller spot changes shape. Several dark features can fall inside the same search circle. A blank result means no qualifying center fell inside.')+'</p><div class=ey>Eight additional frames &nbsp; / &nbsp; unique matches</div>'+[.35,.45,.55].map(k=>stat((k===threshold?'● ':'')+Math.round(k*100)+'% of local median',small(1,k)+'/8 small · '+small(4,k)+'/8 large')).join('')+'<p>These tests reuse the original rotation fit. The revised detector counts dark cores within 7 pixels. It smooths the larger image and applies a minimum area at each scale. Resolution alone cannot explain all differences.</p><small>The initial five frames informed the revised test. All eight checks share the same solar sequence. The final prediction for Dec 12 at 12:10:38 UTC remains unscored.</small>')
 }
 $('corePrev').onclick=()=>{i=Math.max(0,i-1);update()};$('coreNext').onclick=()=>{i=Math.min(12,i+1);update()};$('coreTime').oninput=e=>{i=+e.target.value;update()};$('coreCut').onchange=e=>{threshold=+e.target.value/100;update()};$('coreTrack').onchange=e=>{track=e.target.value;update()};$('coreMarks').onclick=e=>{marks=!marks;e.target.classList.toggle('on',marks);update()};update()
}
