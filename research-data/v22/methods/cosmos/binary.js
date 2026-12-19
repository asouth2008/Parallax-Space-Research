let conflictId=2965,binaryDB,accelView=false,binaryId=5217;
function binaries(){return binaryDB??=load('binary')}
function connectBinary(){
 const d=binaries(),m=new Map(d.hg.map(x=>[x.id,x]));
 for(const r of points){r.anom=m.get(+r.id);let o=d.orbits.find(v=>v.id==r.id||v.comp==r.id);if(o){r.pairName=o.name+' '+o.label;r.system=o.id}}
}
function highlightMotion(){
 if(starMotion)$('moving').click();
 accelView=!accelView;$('accelView').classList.toggle('on',accelView);
 txt('caption',accelView?'Gold · motion flags. Blue · other matches. Coral · 10 speed conflicts. 361 motion flags include five coral points. Dim · outside comparison.':subs[1]);queue()
}
function binaryNotes(r){
 let h=r.anom,q=r.rv_flag?binaries().rv.find(a=>a.id==r.id):null;
 return (r.system?'<button onclick="openBinary('+r.system+')">'+r.pairName.split(' ').slice(0,2).join(' ')+' · binary →</button> ':'')+(r.rv_flag?'<button onclick="conflictId=+points[chosen].id;openField(27)">Velocity evidence →</button> ':'')+(q?.system_rv!=null?'<button id=sysSwitch onclick="swapVelocity()">'+(r.baseV?'Restore CNS5 speed':'Use fitted system speed')+'</button>'+stat(r.baseV?'Fitted speed active':'Alternative speed',fmt(q.system_rv,3)+' km/s')+stat('Path difference here',fmt(q.delta_pc_10k*Math.abs(year)/10000,4)+' pc'):'')+(h?'<details><summary>Hipparcos and Gaia · '+(h.chi2>=11.8?'flagged':'compared')+'</summary>'+stat('Constant motion χ²',fmt(h.chi2,3))+stat('Gaia − long baseline',fmt(h.speed_ms,1)+' m/s')+stat('Approx. transverse drift',fmt(h.accel_msyr,2)+' m/s per yr')+'<p>A difference between short and long measurements can come from an orbit or measurement errors. The atlas keeps straight-line trajectories.</p></details>':'')
}
function openBinary(i){binaryId=i;openField(26)}
function swapVelocity(){
 let r=points[chosen],q=binaries().rv.find(v=>v.id==r.id);
 if(r.baseV){[r.rv,r.vx,r.vy,r.vz]=r.baseV;r.baseV=null}
 else{
  r.baseV=[r.rv,r.vx,r.vy,r.vz];let l=r.l*rad,b=r.b*rad,dv=q.system_rv-r.rv;
  r.rv=q.system_rv;r.vx+=dv*cos(b)*cos(l);r.vy+=dv*cos(b)*sin(l);r.vz+=dv*sin(b)
 }
 r.p=coords(r);choose(chosen,true)
}
function testSpeed(id){
 nearbyView(id);zoom=9;$('epoch').value=10000;$('epoch').oninput({target:$('epoch')});swapVelocity()
}
function conflictLab(){
 let d=binaries(),id=conflictId,rs=d.rv.slice().sort((a,b)=>Math.abs(b.rv_difference)-Math.abs(a.rv_difference));
 tab('<div class=ey>Line-of-sight velocity &nbsp; / &nbsp; km per second</div><h2>Ten stars with conflicting speeds</h2><p>Choose a row. Each horizontal line joins the earlier catalog speed to the Gaia DR3 measurement. White ticks indicate a DR4 value when available.</p><div id=rvList></div><p><span style="color:#f8bb6a">● CNS5</span> &nbsp; <span style="color:#61e0d6">● DR3</span> &nbsp; │ DR4 &nbsp; · &nbsp; Same scale from −80 to +90 km/s</p>','')
 function draw(){
  let x=v=>100*(v+80)/170;
  html('rvList',rs.map(q=>'<button data-rv="'+q.id+'" style="width:100%;margin:2px 0;display:grid;gap:10px;grid-template-columns:46px 1fr 62px;align-items:center;font-variant-numeric:tabular-nums" class="'+(q.id===id?'on':'')+'"><b>'+q.id+'</b><span style="height:20px;position:relative;background:linear-gradient(to right,transparent 46.8%,#48617c 47%,transparent 47.5%)"><span style="position:absolute;top:9px;background:#91a4c4;height:2px;left:'+Math.min(x(q.rv0),x(q.radial_velocity))+'%;width:'+Math.abs(x(q.rv0)-x(q.radial_velocity))+'%"></span>'+[q.rv0,q.radial_velocity,q.dr4_radial_velocity].map((v,j)=>v==null?'':'<span style="position:absolute;left:'+x(v)+'%;transform:translateX(-50%);top:'+(j===2?0:5)+'px;width:'+(j===2?2:10)+'px;height:'+(j===2?20:10)+'px;border-radius:6px;background:'+['#f8bb6a','#61e0d6','#fff'][j]+'"></span>').join('')+'</span><b style="text-align:right">'+(q.rv_difference>0?'+':'')+fmt(q.rv_difference,1)+'</b></button>').join(''));
  document.querySelectorAll('[data-rv]').forEach(k=>k.onclick=()=>{id=conflictId=+k.dataset.rv;draw()})
  let r=rs.find(v=>v.id===id),fits=d.fits.filter(v=>v.id===id&&v.linked);
  html('rhs','<div class=ey>Nearby stars &nbsp; / &nbsp; Hipparcos + Gaia</div><h2>CNS5 '+id+'</h2>'+stat('CNS5 · retained on map',fmt(r.rv0,2)+' km/s')+stat('Gaia DR3',fmt(r.radial_velocity,2)+' km/s')+stat('Gaia DR4',r.dr4_radial_velocity==null?'No matched value':fmt(r.dr4_radial_velocity,2)+' ± '+fmt(r.dr4_radial_velocity_error,2))+stat('HGCA χ²',fmt(r.hg_chi2,2))+'<p>'+ (fits.length?'A short orbit could contribute to the discrepancy. The listed fits may share data. Their periods alone cannot reconstruct a catalog radial velocity.':'No matching two-body fit in this query. Unresolved multiples and measurement systematics remain possible.')+'</p>'+fits.map(v=>'<div class=ey>'+v.solution_type+'</div>'+stat('Period',fmt(v.period,5)+' d')+stat('Eccentricity',fmt(v.eccentricity,4))+(v.low_kms==null?'':stat('Allowed primary speeds',fmt(v.low_kms,1)+' to '+fmt(v.high_kms,1)+' km/s')+stat('System speed',fmt(v.center_of_mass_velocity,2)+' km/s')+stat('Shift after 10,000 yr',fmt(r.delta_pc_10k,3)+' pc')+'<small>Distance between two linear projections using the earlier and fitted system speeds. Other velocity components stay fixed.</small>')).join('')+'<p>Four of ten have DR4 two-body fits. Both earlier speeds fall inside the modeled range for all four. The DR4 speed repeats the fitted system velocity in each case. Count that evidence once. A missing fit leaves the cause open.</p><button onclick="nearbyView('+id+')">Find in 3D →</button> '+(r.system_rv!=null?'<button onclick="testSpeed('+id+')">Compare at +10,000 yr</button>':''))
 }
 draw()
}
function binaryLab(){
 const d=binaries(),o=d.orbits.find(r=>r.id===binaryId),cyg=o.id===5217,gj=o.id===4001,depth=gj?load('depth618'):null;
 let mode=cyg?'plates':gj?'depth':'orbit',yaw=0,pitch=0,t=2016,speed=99,run=false,plate=0,enhance=true,overlay=true,token=0;
 tab('<div class=row><select aria-label="Double star" id=binSelect>'+[5217,4001,89,...d.orbits.map(q=>q.id).filter(i=>![5217,4001,89].includes(i))].map(i=>{let q=d.orbits.find(r=>r.id===i);return opt(i,q.name+' · '+q.label)}).join('')+'</select><button id=binOrbit>3D orbit</button><button id=binPhotos>Plates</button>'+(gj?'<button id=binDepth>Depth test</button>':'')+'</div><canvas id=binScene width=900 height=660 style="width:100%;border-radius:12px;display:block;touch-action:pan-y;background:#060d19"></canvas><div id=binKnobs></div><div id=binKey></div>','');
 let cv=$('binScene'),g=cv.getContext('2d'),frames,sp;
 $('binSelect').value=o.id;$('binSelect').onchange=e=>{binaryId=+e.target.value;binaryLab()};
 function label(txt,x,y,color='#b9cada',size=19){g.save();g.font=size+'px system-ui';g.fillStyle=color;g.fillText(txt,x,y);g.restore()}
 function line(a,b,c,w=2,dash=[]){g.save();g.strokeStyle=c;g.lineWidth=w;g.setLineDash(dash);g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke();g.restore()}
 function circle(x,y,r,c,fill=false){g.beginPath();g.arc(x,y,r,0,2*pi);g.lineWidth=2;if(fill){g.fillStyle=c;g.fill()}else{g.strokeStyle=c;g.stroke()}}
 function star(p,r,c){
  let h=g.createRadialGradient(...p,0,...p,r*5);h.addColorStop(0,c);h.addColorStop(.21,c+'88');h.addColorStop(.55,c+'22');h.addColorStop(1,c+'00');circle(...p,r*5,h,true);circle(...p,r,c,true);circle(...p,r*.6,'#fff7dc',true)
 }
 function backdrop(){let grad=g.createLinearGradient(0,0,900,660);grad.addColorStop(0,'#102339');grad.addColorStop(.57,'#060e1c');grad.addColorStop(1,'#0b192a');g.fillStyle=grad;g.fillRect(0,0,900,660)}
 function nav(){
  return '<div class=row><button id=locA>CNS5 '+o.id+'</button><button id=locB>CNS5 '+o.comp+'</button>'+(gj?'':'<button onclick="openBinary(4001)">GJ 618 depth →</button>')+'</div>'
 }
 function jump(){$('locA').onclick=()=>nearbyView(o.id);$('locB').onclick=()=>nearbyView(o.comp)}
 function showPlates(){
  if(cyg){sp??=load('spikes');frames=sp.frames}else frames=load('pairimages').filter(q=>q.id===o.id).sort((a,b)=>a.date.localeCompare(b.date));
  let v=frames[plate],a=cyg?sp.results.filter(k=>k.key===v.key):[],p=cyg?a[0]:v;
  let stamp=++token,m=new Image();backdrop();
  m.onload=()=>{
   if(token!==stamp||$('binScene')!==cv)return;
   let wh=cyg?628:570,l=(900-wh)/2,u=(660-wh)/2;
   g.drawImage(m,l,u,wh,wh);
   let sc=wh/(cyg?264:90);
   if(overlay&&cyg){
    for(let n=0;n<2;n++){
     let x=450+sc*v.x[n],y=330+sc*v.y[n],cc=n?'#ffc87c':'#61e7df';
     for(let k of [-1,1]){line([x+k*16,y],[x+k*wh*.39,y],cc,1.7,[6,7]);line([x,y+k*16],[x,y+k*wh*.39],cc,1.7,[6,7])}
     circle(x,y,13,cc);label(n?'B':'A',x+15,y-10,cc,23)
    }
   }else if(overlay){
    for(let [e,h] of [[0,0],v.p])circle(450-e*sc,330-h*sc,15,'#ffca82');
    if(v.matches[1][0]!=null)for(let k of [0,2])circle(450-v.matches[1][k]*sc,330-v.matches[1][k+1]*sc,7,'#70fff4')
   }
   label('DSS',20,38,'#7ce3d9');label(p.date.slice(0,4),20,76,'#fff',26);
   let size=cyg?30:10;line([23,605],[23+size*sc,605],'#b8d5e6',3);label(size+'″',23,632)
  };
  m.src=cyg?enhance?v.fil:v.raw:v.img;
  html('binKnobs','<div class=row>'+frames.map((q,j)=>'<button data-plate="'+j+'" class="'+(plate===j?'on':'')+'">'+(cyg?sp.results.find(r=>r.key===q.key).date:q.date).slice(0,4)+'</button>').join('')+'<button id=bGuide class="'+(overlay?'on':'')+'">Markers</button>'+(cyg?'<button id=bWings class="'+(enhance?'on':'')+'">Enhance spikes</button>':'')+'</div>');
  html('binKey','<small>'+(cyg?'The two sets of spikes cross at the estimated star centers. Switch off the markers to inspect the scan. Both views use the same pixels.':'Gold circles show model locations around an extrapolated primary. Cyan rings mark separate detections at the middle cutoff. North up, east left. Field width 90″.')+'</small>');
  document.querySelectorAll('[data-plate]').forEach(k=>k.onclick=()=>{plate=+k.dataset.plate;showPlates()});$('bGuide').onclick=()=>{overlay=!overlay;showPlates()};if(cyg)$('bWings').onclick=()=>{enhance=!enhance;showPlates()};
  let photo;
  if(cyg)photo=stat('From spike intersections',fmt(p.rho,2)+'″')+stat('Position angle',fmt(p.pa,2)+'°')+stat('Orbit at plate date',fmt(p.model_sep,2)+'″')+stat('Vector difference',fmt(p.residual,2)+'″')+stat('Five spike selections',fmt(Math.min(...a.map(z=>z.rho)),2)+' – '+fmt(Math.max(...a.map(z=>z.rho)),2)+'″')+'<p>The saturated cores merge. The outer diffraction spikes preserve two horizontal and two vertical lines. Intersect them to estimate both centers.</p><p>Separation grew by 2.91″ between 1951 and 1991. The smaller 1989–1991 difference lies within the spread from changing the measurement window.</p><button onclick="lookBack(5217)">Inspect blended detections →</button>';
  else photo=stat('Survey plate',v.plate)+stat('Orbit separation',fmt(Math.hypot(...v.p),2)+'″')+v.matches.map((z,j)=>stat([35,55,75][j]+'% of peak above sky',z[4]==null?'Unresolved':fmt(z[4])+'″')).join('')+'<p>'+(v.matches.some(m=>m[4]!=null)?'These are geometric center estimates. Saturation, filter differences and blending can shift them.':'No two distinct centers pass the position checks. The image alone cannot validate the binary separation.')+'</p><p>Of 65 new scans, nine passed at least two cutoffs. </p>'+(o.id===89?'':'<button onclick="openBinary(89);document.getElementById(\'binPhotos\').click()">GJ 15 plates →</button>');
  html('rhs','<div class=ey>Photographic evidence &nbsp; / &nbsp; '+p.date+'</div><h2>'+o.name+'</h2>'+photo+nav());jump()
 }
 function model(E){
  let i=o.inc*rad,n=o.node*rad,w=o.omega*rad,X=o.a*o.d*(cos(E)-o.e),Y=o.a*o.d*Math.sqrt(1-o.e*o.e)*sin(E),a=X*cos(w)-Y*sin(w),b=X*sin(w)+Y*cos(w);
  return [a*sin(n)+b*cos(i)*cos(n),a*cos(n)-b*cos(i)*sin(n),b*sin(i)].map(z=>z*o.flip)
 }
 function kepler(t){let m=(t-o.t0)*2*pi/o.period,E=m+o.e*sin(m);for(let j=0;j<18;j++)E-=(E-o.e*sin(E)-m)/(1-o.e*cos(E));return model(E)}
 function phase(dt,vz){
  let x=[...depth.xy.map(n=>n*o.d),depth.depth],v=[...depth.vxy,vz/4.74047],mu=4*pi*pi*.570,R=depth.R,a=1/(2/R-Math.hypot(...v)**2/mu),n=Math.sqrt(mu/a**3),C=1-R/a,S=x.reduce((sum,q,j)=>sum+q*v[j],0)/Math.sqrt(mu*a),l=-12,h=12;
  for(let j=0;j<46;j++){let e=(h+l)/2;if(e-C*sin(e)+S*(1-cos(e))>n*dt)h=e;else l=e}
  let e=(h+l)/2;return x.map((q,j)=>(1-a/R*(1-cos(e)))*q+(dt-(e-sin(e))/n)*v[j])
 }
 function chart(){
  backdrop();const test=mode==='depth',f=test?depth.family[speed]:null,k=244/(test?59:o.a*o.d*(1+o.e)),center=[450,330];
  function project([x,y,z]){let u=x*cos(yaw)+z*sin(yaw),v=z*cos(yaw)-x*sin(yaw);return [450-u*k,330-(y*cos(pitch)+v*sin(pitch))*k]}
  function path3(pts,c,w=2){g.beginPath();pts.forEach((p,i)=>{let a=project(p);if(!i)g.moveTo(...a);else g.lineTo(...a)});g.lineWidth=w;g.strokeStyle=c;g.stroke()}
  let s=test?10:10**Math.floor(Math.log10(65/k));if(k*s<22)s*=5;if(k*s<38)s*=2;
  for(let j=1;j<=8;j++)path3(Array.from({length:121},(_,m)=>[j*32*cos(m*pi/60)/k,j*32*sin(m*pi/60)/k,0]),'#34506a77',1.2);
  for(let a of [[1,0,0],[0,1,0],[0,0,1]])line(center,project(a.map(x=>x*236/k)),'#58718988',1.5,[7,8]);
  if(test){for(let j=0;j<199;j+=11)path3(Array.from({length:63},(_,m)=>phase(m-28,depth.family[j].vz)),'#8ea5fb40',2);
   path3(Array.from({length:127},(_,m)=>phase(m*.5-28,f.vz)),'#63eddf',3)}
  else path3(Array.from({length:421},(_,m)=>model(2*pi*m/420)),'#77dcd6',2.4);
  let vec=test?phase(t-2017.5,f.vz):kepler(t),p=project(vec),foot=project([vec[0],vec[1],0]);
  line(center,p,'#fbcc87',1.6,[6,6]);line(foot,p,'#d1dcfb',2,[4,6]);circle(...foot,5,'#e0e6ff');
  star(center,11,'#ffc480');star(p,8,'#91d8ff');
  label(test?'GJ 618   /   TWO-BODY TRIAL':o.name+'    /    '+o.ref,24,40,'#98dbde',21);
  label(fmt(t,1).replace(',','')+'   ·   '+fmt(Math.hypot(vec[0],vec[1])/o.d,3)+'″ projected',24,76,'#ffffff',23);
  label(!yaw&&!pitch?'N ↑    E ←':'Tilted view',748,40);line([35,598],[35+k*s,598],'#c5dfef',3);label(fmt(s,3)+' AU',35,630);
  label('Separation   '+fmt(Math.hypot(...vec),1)+' AU',575,629,'#ffd298',20);
  txt('binDate',t.toFixed(1));if(test)txt('binSpeed',fmt(f.vz,2)+' km/s');
  if(test)html('depOut',stat('Projected in 2036',fmt(f.rho2036,3)+'″')+stat('Projected in 2050',fmt(f.rho2050,3)+'″')+stat('HGCA vector difference',fmt(f.resid,3)+' mas/yr'))
 }
 function panel(){
  let test=mode==='depth',ang=d.directions.filter(v=>v.system===o.id),start=test?1990:2016-o.period/2,end=test?2050:2016+o.period/2;
  html('binKnobs','<div class=row><button id=bTilt>Tilt</button><button id=bSky>Sky view</button><button id=bNow>Reference</button><input type=range aria-label="Orbit year" id=binYear min="'+start+'" max="'+end+'" step="any" value="'+t+'" style="flex:1;min-width:75px"><b id=binDate></b></div>'+(test?'<div class=row><label for=binVel>Radial difference</label><input id=binVel type=range min=0 max=198 value="'+speed+'" style="flex:1;min-width:88px"><b id=binSpeed></b></div>':''));
  html('binKey','<small>Drag to rotate. Gold is the reference star. Blue traces relative motion. The dashed drop to the grid shows depth. '+(test?'Faint curves sample possible velocities for one choice of depth sign.':'The catalog orbit is a model. The sign of depth can be ambiguous. The slider spans one modeled period.')+'</small>');
  let txt1=test?'<div class=ey>GJ 618 &nbsp; / &nbsp; 199 possible velocities</div><h2>How far apart?</h2>'+stat('Projected at 2017.5',fmt(depth.proj,2)+' AU')+stat('Acceleration of A',fmt(depth.acc,3)+' mas/yr²')+stat('Estimated depth magnitude',fmt(depth.depth,1)+' AU')+stat('Conditional separation',fmt(depth.R,1)+' AU')+'<p>The companion lies almost exactly along the measured acceleration. Assume masses of 0.394 and 0.176 Suns and gravity from B alone. The resulting distance is far smaller than the tentative catalog orbit implies.</p><div id=depOut></div><p>Slide the unknown relative radial velocity. The tracks stay close on the sky for several years, then diverge. The far side and near side can look identical. These are scenarios, with no assigned probabilities.</p><small>The secondary has a poor DR4 single-star fit. Other companions, mass error or astrometric bias would change this inference. The Hipparcos–Gaia check shares Gaia data.</small>':'<div class=ey>Visual orbit &nbsp; / &nbsp; WDS '+o.wds+'</div><h2>'+o.name+'</h2>'+stat('Orbit grade · 1 best',o.grade+' / 5')+stat('Modeled period',fmt(o.period,2)+' yr')+stat('Semimajor axis',fmt(o.a*o.d,2)+' AU')+stat('Eccentricity',fmt(o.e,4))+stat('Implied mass · consistency test',fmt(o.mass,3)+' M☉')+stat('2016 catalog separation',fmt(o.rho,3)+'″')+stat('2016 vector difference',fmt(o.off16,3)+'″')+stat('2017.5 vector difference',fmt(o.off17,3)+'″')+(o.mass>4?'<p class=warn>This fit gives a suspicious mass for the stars. The short observed arc can constrain projected separation while leaving depth poorly determined.</p>':'')+(gj?'<button onclick="document.getElementById(\'binDepth\').click()">Test a gravitational alternative</button>':'')+'<div class=ey style="margin-top:14px">Direction toward the companion</div>'+ang.map(z=>z.angle4!=null?stat('DR4 · CNS5 '+z.id,fmt(z.angle4,2)+'° off'+(z.flags?' · flagged':'')):z.hgangle!=null?stat('HGCA · CNS5 '+z.id,fmt(z.hgangle,2)+'° off'):'').join('')+'<small>DR4 compares sky acceleration to the companion direction. HGCA uses a proper-motion difference. '+(o.flip===-1?'The plotted orbit reverses the component order to align with Gaia. ':'')+'Gaia releases share observations. A small offset alone cannot prove an orbit.</small>';
  html('rhs',txt1+nav());jump();$('binYear').oninput=e=>{t=+e.target.value;chart()};if(test)$('binVel').oninput=e=>{speed=+e.target.value;chart()};
  $('bSky').onclick=()=>{yaw=pitch=0;chart()};$('bTilt').onclick=()=>{yaw=.68;pitch=-.5;chart()};$('bNow').onclick=()=>{t=test?2017.5:2016;$('binYear').value=t;chart()};chart()
 }
 function change(m){
  token++;mode=m;cv.style.touchAction=m==='plates'?'pan-y':'none';cv.style.cursor=m==='plates'?'default':'grab';t=m==='depth'?2017.5:2016;yaw=m==='depth'?.72:0;pitch=m==='depth'?-.55:0;
  $('binOrbit').classList.toggle('on',m==='orbit');$('binPhotos').classList.toggle('on',m==='plates');if(gj)$('binDepth').classList.toggle('on',m==='depth');if(m==='plates')showPlates();else panel()
 }
 let drag=null;
 cv.onpointerdown=e=>{if(mode==='plates')return;cv.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,yaw,pitch]};
 cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]+(e.clientX-drag[0])*.012;pitch=drag[3]+(e.clientY-drag[1])*.012;chart()};
 cv.onpointercancel=cv.onpointerup=cv.onlostpointercapture=()=>drag=null;
 $('binOrbit').onclick=()=>change('orbit');$('binPhotos').onclick=()=>change('plates');if(gj)$('binDepth').onclick=()=>change('depth');change(mode)
}
