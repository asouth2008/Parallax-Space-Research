let dwarfMode=false,lvCache,selected31='ngc_0147',other31='ngc_0185',mode31=false,specCache,globeNo=3;
function dwarfs(){
 if(!lvCache){let q=load('dwarfs');lvCache=q.data.map(t=>Object.fromEntries(q.columns.map((k,i)=>[k,t[i]])))}
 return lvCache
}
function toM31(){
 let r=points[chosen],v=dwarfs().find(t=>dwarfMode?t.key===r.key:t.old_name===r.name);
 if(v&&(v.anchor||v.x!=null)){selected31=v.key;mode31=v.x==null}
 openField(16)
}
function showDwarf(){
 go(0);scale(3,true);zoom=6;choose(points.findIndex(t=>t.key===selected31),true);if(narrow())$('right').classList.add('open')
}
function dragPlate(canvas,rotate,pick,end){
 let start=null;
 canvas.style.touchAction='none';canvas.style.cursor='grab';
 canvas.onpointerdown=e=>{start=[e.clientX,e.clientY,0];canvas.setPointerCapture(e.pointerId)};
 canvas.onpointermove=e=>{if(!start)return;
  let dx=e.clientX-start[0],dy=e.clientY-start[1];start=[e.clientX,e.clientY,start[2]+Math.hypot(dx,dy)];
  if(start[2]>4)rotate(dx/canvas.clientWidth,dy/canvas.clientWidth)
 };
 canvas.onpointerup=e=>{if(!start)return;let r=canvas.getBoundingClientRect();if(start[2]<=4&&pick)pick((e.clientX-r.left)/r.width*canvas.width,(e.clientY-r.top)/r.height*canvas.height);start=null;end?.()};
 canvas.onpointercancel=()=>{start=null;end?.()}
}
function andromedaLab(){
 const d=load('m31'),all=dwarfs().filter(t=>t.anchor||t.x!=null),stars=all.filter(v=>v.anchor),find=k=>all.find(v=>v.key===k),plate=new Image();
 let yaw=.99,pitch=.37,H=776.247,targets=[],detail=false;
 tab('<div class=row><button id=sky31>Survey image</button><button id=space31>3D depth</button><select id=object31 aria-label="Dwarf galaxy"></select></div><canvas id=field31 width=1200 height=1080 style="border-radius:12px"></canvas><div class=row><button id=zoom31>Enlarge</button><button id=close31>28 kpc pair</button><button id=wide31>243 kpc pair</button></div><div id=shift31><div class=row><label for=dist31>Trial M31 distance</label><input id=dist31 type=range min=720 max=830 value=776.247 step=.001><button id=reset31>Reset</button></div><div id=count31></div></div><p id=caption31></p>','');
 let cv=$('field31'),g=cv.getContext('2d');
 function draw(){
  targets=[];let v=find(selected31),b=find(other31);
  const label=(t,x,y,c)=>{g.font='bold 24px system-ui';g.fillStyle=c;g.lineWidth=7;g.strokeStyle='#061120';g.strokeText(t,x,y);g.fillText(t,x,y)};
  function spot(t,x,y,r,c){g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill();if(t)targets.push([x,y,t])}
  function mark(x,y,c,r){g.strokeStyle=c;g.lineWidth=4;g.beginPath();g.arc(x,y,r,0,7);g.stroke()}
  if(!mode31){
   if(!plate.naturalWidth)return;cv.height=1080;let f=detail?2.8:1,ox=clamp(600-.6*f*v.x,1200*(1-f),0),oy=clamp(540-v.y*1080/plate.height*f,1080*(1-f),0);g.drawImage(plate,ox,oy,1200*f,1080*f);
   for(let t of all)if(t.x!=null){let x=t.x*.6*f+ox,y=t.y*1080/plate.height*f+oy;targets.push([x,y,t]);if(t===v||v.anchor&&t===b){mark(x,y,t===v?'#61ffed':'#ff955a',12*f+8);if(t===v)mark(x,y,'#7ef4ee77',12*f+15)}}
   return
  }
  cv.height=900;
  let grad=g.createRadialGradient(600,450,10,600,450,620);grad.addColorStop(0,'#152d47');grad.addColorStop(1,'#040b17');g.fillStyle=grad;g.fillRect(0,0,1200,900);
  let scale=(detail?680:410)/Math.max(315,...stars.map(t=>Math.hypot(t.east,t.north,H-t.parallel)));
  function p(x,y,z){let u=x*cos(yaw)+z*sin(yaw),w=z*cos(yaw)-x*sin(yaw);return [600+u*scale,450-(y*cos(pitch)-w*sin(pitch))*scale,w]}
  function line(a,b,c,w=2){g.beginPath();g.moveTo(...a.slice(0,2));g.lineTo(...b.slice(0,2));g.strokeStyle=c;g.lineWidth=w;g.stroke()}
  for(let i=-300;i<=300;i+=50){line(p(-300,i,0),p(300,i,0),'#829cc329');line(p(i,-300,0),p(i,300,0),'#829cc329')}
  let at=t=>p(-t.east,t.north,H-t.parallel);
  for(let t of stars)line(p(-t.east,t.north,0),at(t),t.parallel<H?'#5adbc757':'#efa96755');
  let us=p(0,0,300);line(p(0,0,0),us,'#d8f3ff87');label('Toward us',us[0]-54,us[1]+33,'#dae4f5');
  line(at(v),at(b),'#ffdfac',3);
  spot(null,600,450,12,'#ffffff');label('M31',618,444,'#fff');
  for(let t of stars.sort((a,b)=>at(a)[2]-at(b)[2])){
   let [x,y]=at(t),c=t.parallel<H?'#7befe0':'#ffad70';spot(null,x,y,16,c+'24');spot(t,x,y,8,c)
  }
  for(let t of [b,v]){let [x,y]=at(t);mark(x,y,'#fff',15);label(t.name,clamp(x+15,20,940),y+(t===v?-21:38),'#fff')}
  label('NEAR  '+stars.filter(t=>t.parallel<H).length,32,50,'#7befe0');label('FAR  '+stars.filter(t=>t.parallel>=H).length,205,50,'#ffad70');
  label('Grid interval   50 kpc',30,863,'#a9bed7');
  txt('count31',fmt(H,2)+' kpc  ·  '+stars.filter(t=>t.parallel<H).length+' of 32 on our side of the plane')
 }
 function show(){
  let v=find(selected31);
  if(mode31&&!v.anchor||!mode31&&v.x==null)v=find(selected31='ngc_0147');
  if(selected31===other31)other31=v.key==='ngc_0147'?'ngc_0185':'ngc_0147';
  let b=find(other31),pair=d.pairs.find(r=>[r.key1,r.key2].includes(selected31)&&[r.key1,r.key2].includes(other31));
  const options=arr=>arr.slice().sort((a,b)=>a.name.localeCompare(b.name)).map(t=>opt(t.key,t.name)).join('');
  html('object31',options(all.filter(t=>mode31?t.anchor:t.x!=null)));$('object31').value=selected31;
  txt('zoom31',detail?'Full view':'Enlarge');$('sky31').classList.toggle('on',!mode31);$('space31').classList.toggle('on',mode31);$('shift31').hidden=!mode31;
  txt('caption31',mode31?'Drag to rotate. Each line ends at the plane through M31 perpendicular to our sightline. The slider moves this plane only. Numbers in the table use the published distance.':'Tap a yellow circle to identify its likely galaxy. The teal outline marks your selection. Orange marks its comparison partner when shown. NASA / ESA / DSS2 / A. Savino / J. DePasquale / A. Fujii.');
  html('rhs','<div class=ey>Andromeda  /  '+(mode31?'32 distance tracers':'28 survey markers')+'</div><h2>'+v.name+'</h2>'+stat('RA · Dec',fmt(v.ra,4)+'° / '+fmt(v.dec,4)+'°')+stat('Sun distance',fmt(v.d,1)+' kpc')+stat('Relative to M31 plane',fmt(Math.abs(v.depth),1)+' kpc '+(v.depth>0?'near':'far'))+stat('3D radius from M31',fmt(v.r31,1)+' kpc')+(v.loo_px==null?'':stat('Held-out marker offset',fmt(v.loo_px,1)+' px'))+(v.anchor?stat('Near-side fraction in trials',fmt(v.side_prob_0*100,1)+'%'):'<p>This image marker falls outside the 32-object distance sample.</p>')+'<div class=row><button onclick="showDwarf()">Locate in 3D atlas →</button></div>'+
  (pair?'<div class=ey>Compare positions</div><div class=row><select id=other31 aria-label="Comparison galaxy">'+options(stars.filter(t=>t!==v))+'</select></div>'+stat('Apparent separation',fmt(pair.angle_deg,3)+'°')+stat('Transverse term',fmt(pair.transverse_kpc,1)+' kpc')+stat('Distance difference',fmt(pair.depth_kpc,1)+' kpc')+stat('3D separation',fmt(pair.separation_kpc,1)+' kpc')+stat('Simulated 5th–95th',fmt(pair.p05_kpc,1)+' – '+fmt(pair.p95_kpc,1)+' kpc')+(pair.delta_vlos==null?'':stat('Radial speed difference',fmt(pair.delta_vlos,1)+' km/s'))+'<p>Two distances and a sky angle give the separation. Relative orbits also need transverse velocities.</p>':'')+
  '<details><summary>How can 22 kpc become 243 kpc?</summary><p>Of 496 pairs, 12 fall within 2° on the sky. The closest and farthest of those 12 have almost the same transverse term. Andromeda XXV and NGC 147 differ by 17 kpc along our sightlines. Cassiopeia II and III differ by 242 kpc.</p><p>The latter pair was over three times farther apart in 97% of 100,000 trials with independent distance modulus errors. The examples were selected after comparing all pairs.</p></details><details><summary>How reliable is the near-side pattern?</summary><p>At 776.25 kpc, 25 of 32 lie on our side. In 40,000 distance trials the middle 90% span 17–30. Sharing a 0.04 mag calibration term gives 18–30. The host distance moves the whole plane. These trials omit selection bias and do not test isotropy.</p><p>Four named circles seeded a sky projection. A fit using the other 27 recovered each assigned neighbor. These are inferred labels on the published illustration. The 32 tracers use the Savino 2022 distance reference and M31 host flag in the Local Volume Database.</p></details><a target=_blank rel=noopener href="https://arxiv.org/abs/2206.02801">Savino et al. ↗</a>');
  if(pair){$('other31').value=other31;$('other31').onchange=e=>{other31=e.target.value;show()}}draw()
 }
 $('zoom31').onclick=()=>{detail=!detail;show()};
 $('close31').onclick=()=>{selected31='andromeda_25';other31='ngc_0147';detail=false;show()};
 $('wide31').onclick=()=>{selected31='cassiopeia_2';other31='cassiopeia_3';detail=false;show()};
 $('sky31').onclick=()=>{detail=false;mode31=false;show()};$('space31').onclick=()=>{detail=false;mode31=true;show()};
 $('dist31').oninput=e=>{H=+e.target.value;draw()};$('reset31').onclick=()=>{detail=false;yaw=.99;pitch=.37;$('dist31').value=H=776.247;show()};
 $('object31').onchange=e=>{selected31=e.target.value;show()};
 dragPlate(cv,(x,y)=>{if(mode31){yaw+=x*5;pitch=clamp(pitch+y*5,-1.55,1.55);draw()}},(x,y)=>{let a=targets.map(([u,v,t])=>[Math.hypot(u-x,v-y),t]).sort((a,b)=>a[0]-b[0]);if(a[0]?.[0]<46){selected31=a[0][1].key;show()}});
 plate.onload=()=>{if($('field31')===cv)draw()};plate.src=d.img;show()
}
function spectralLinks(name){
 specCache??=load('specindex');
 let a=specCache[name];if(!a)return;
 $('rhs').insertAdjacentHTML('beforeend','<details><summary>'+a.length+' archived spectra · sources</summary><p>Index only. Reductions can share the same exposures.</p>'+a.map(([label,n,l,r,b])=>'<p>'+label+' · '+n+' points'+(l!=null&&r!=null?' · '+fmt(l,3)+'–'+fmt(r,3)+' μm':'')+(b?' <a href="https://ui.adsabs.harvard.edu/abs/'+encodeURIComponent(b)+'/abstract" target=_blank rel=noopener>'+b+' ↗</a>':'')+'</p>').join('')+'</details>'+(name==='WASP-39 b'?'<button onclick="openField(17)">Inspect Webb spectra →</button>':''))
}
function webbLab(){
 const d=load('transit39'),q=d.series;
 tab('<div class=row><select id=instrument39 aria-label="Webb reduction">'+Object.keys(q).map(k=>opt(k,k)).join('')+'</select><select id=window39 aria-label="Band">'+['4.3 μm · broad','4.3 μm · core','4.05 μm · check','Full spectrum'].map((s,i)=>opt(i,s)).join('')+'</select><button id=compare39>Compare</button></div><canvas width=1000 height=610 id=spec39></canvas><p id=reading39></p><p>Teal points show the fraction of starlight blocked by the planet. Each vertical bar gives a reported uncertainty. Gold shading marks the test window. Blue shading marks the two reference bands.</p>','');
 $('instrument39').value='G395H';let overlay=false;
 function display(){
  let id=$('instrument39').value,k=+$('window39').value,b=d.bands[k],series=q[id],r=d.contrasts.find(a=>a.reduction===id&&a.band===k),partner=id==='G395H'?'PRISM':'G395H';
  if(!r){$('window39').value=3;b=null}
  for(let i=0;i<3;i++)$('window39').options[i].disabled=!d.contrasts.some(t=>t.reduction===id&&t.band===i);
  let left=b?b[0][0]-.05:series[0][0]-.04,right=b?b[2][1]+.05:series.at(-1)[0]+.04;
  let inrange=arr=>arr.filter(p=>p[0]>=left&&p[0]<=right),more=overlay?inrange(q[partner]):[],data=inrange(series),a=data.concat(more);
  let lo=Math.floor(Math.min(...a.map(t=>t[1]-t[2]))/200)*200,hi=Math.ceil(Math.max(...a.map(t=>t[1]+t[2]))/200)*200;
  let {g,x,y,mark,line}=plotFrame('spec39',left,right,lo,hi,'Transit depth  /  ppm','Wavelength  /  μm');
  if(b){b.forEach(([l,h],i)=>{g.fillStyle=i===1?'#f6bd5225':'#649ded22';g.fillRect(x(l),53,x(h)-x(l),480)});
   line([[r.left_um,r.left_ppm],[r.right_um,r.right_ppm]],'#d8c799',2);
   line([[r.center_um,r.center_ppm-r.excess_ppm],[r.center_um,r.center_ppm]],'#ffd087',5)
  }
  more.forEach(t=>mark(...t,'#d199f4',4));data.forEach(t=>mark(...t,'#65e6d4',4));
  txt('reading39',id+' · '+data.length+' bins'+(more.length?'   /   Violet · '+partner:'')+'    ·    Tap a point for its value');
  $('spec39').onpointerdown=e=>{let rect=g.canvas.getBoundingClientRect(),X=(e.clientX-rect.left)*1000/rect.width,Y=(e.clientY-rect.top)*610/rect.height;
   let dist=t=>Math.hypot(x(t[0])-X,y(t[1])-Y),t=a.sort((a,b)=>dist(a)-dist(b))[0];txt('reading39',(data.includes(t)?id:partner)+' · '+fmt(t[0],5)+' μm   /   '+fmt(t[1],1)+' ± '+fmt(t[2],1)+' ppm')};
  html('rhs','<div class=ey>Webb  /  transmission spectroscopy</div><h2>WASP-39 b</h2>'+stat('Instrument or reduction',id)+stat('Full series',series.length+' bins')+(r?stat('Excess over baseline',fmt(r.excess_ppm,1)+' ± '+fmt(r.se_ppm,1)+' ppm')+stat('Window',b[1].join(' – ')+' μm')+'<p>'+(k===2?'The smaller feature near 4.05 μm is sensitive to the baseline. Identifying sulfur dioxide requires atmospheric models and additional checks.':'Published studies attribute the broad feature to CO₂. Compare the core with the wider window to see how averaging changes its strength.')+'</p><div class=ey>Same test across reductions · ppm</div>'+d.contrasts.filter(e=>e.band===k).map(t=>stat(t.reduction,fmt(t.excess_ppm,0)+' ± '+fmt(t.se_ppm,0))).join('')+'<p>Inverse variance means and a straight line between the flanking bands. Errors assume independent bins. Several pipelines process the same observations. These values measure contrast, not abundance.</p>':'<p>Choose G395H or PRISM to examine the 4.3 μm band. NIRCam and NIRISS sample shorter wavelengths.</p>')+'<button onclick="openPlanets(&quot;WASP-39&quot;)">Planet record →</button> <a href="https://www.nature.com/articles/s41586-022-05269-w" target=_blank rel=noopener>CO₂ study ↗</a>')
 }
 $('compare39').onclick=e=>{overlay=!overlay;e.target.classList.toggle('on',overlay);display()};$('instrument39').onchange=()=>{if(+$('window39').value===3&&d.contrasts.some(t=>t.reduction===$('instrument39').value))$('window39').value=0;display()};$('window39').onchange=display;display()
}
function openGlobe(i){globeNo=i;openField(18)}
async function globeLab(){
 const names=solar.concat('Moon'),m=globeNo,props=load('phys')[m-1],earth=m===3,sat=m===6,sun=!m;
 tab('<div class=row><select id=globePick aria-label="Body">'+names.map((n,k)=>opt(k,n)).join('')+'</select><button id=spinLeft aria-label="Rotate left">◀</button><button id=spinRight aria-label="Rotate right">▶</button>'+(earth?'<button class=on id=cloudLayer>Clouds</button><button class=on id=nightLayer>Night lights</button>':m===2?'<button id=rockLayer>Surface</button>':'')+'<button id=globeReset>Reset</button></div><canvas width=960 height=740 id=globeView aria-label="Rotate globe" style="border-radius:13px;background:#040914"></canvas>'+(sun?'':'<div class=row><label for=phase>Phase angle</label><input style="flex:1" type=range id=phase min=0 max=175 value=58><span id=phaseValue></span></div>')+'<p>Drag to rotate. Lighting, orientation and surface maps are illustrative. The map stays still until you move it.</p>',
 '<div class=ey>Globe studio  /  '+(sun?'Star':m===9?'Natural satellite':'Planet 0'+m)+'</div><h2>'+names[m]+'</h2>'+
 (props?stat('Mean radius',fmt(props.radius_km,2)+' km')+stat('Equatorial radius',fmt(props.equatorial_radius_km,2)+' km')+stat('Mass',fmt(props.mass_e24,5)+' × 10²⁴ kg')+stat('Density',fmt(props.density,3)+' g/cm³')+stat('Sidereal rotation',fmt(Math.abs(props.rotation_d)*24,2)+' h'+(props.rotation_d<0?' · retrograde':''))+stat('Equatorial gravity',fmt(props.gravity_m_s2,2)+' m/s²')+stat('Escape velocity',fmt(props.escape_kms,2)+' km/s')+'<p>The ratio of mean to equatorial radius sets the globe’s flattening, assuming an oblate spheroid.</p>':sun?'<p>The solar texture represents the photosphere. Brightness and granulation do not show current solar activity.</p>':'<p>The Moon rotates once per orbit relative to the stars. Drag the globe to inspect the far side.</p>'+stat('Mean radius','1,737.4 km')+stat('Mean orbit','384,400 km'))+
 (sun?'<button onclick="openField(23)">Measure rotation →</button>':'')+'<div class=row><button onclick="go(0);scale(0);choose('+(m===9?3:m)+')">Solar System</button>'+(m>=3?'<button onclick="openMoons(&quot;'+(m===9?'Earth':names[m])+'&quot;)">Moon orbits →</button>':'')+'</div><p>'+(['Solar emission','Rocky terrain','Cloud deck and radar-based surface illustration','Clouds and night lights from separate maps','Surface relief','Cloud bands and Great Red Spot','Cloud bands and ring opacity','Atmosphere','Atmosphere','Lunar terrain'][m])+'. Maps adapted from <a target=_blank rel=noopener href="https://www.solarsystemscope.com/textures/">Solar System Scope</a> · CC BY 4.0. <a target=_blank rel=noopener href="https://ssd.jpl.nasa.gov/planets/phys_par.html">JPL physical data ↗</a></p>');
 const cv=$('globeView'),set=$('globePick');set.value=m;set.onchange=()=>{globeNo=+set.value;globeLab()};
 let textures={},lon=earth?-.36:m===9?0:.42,lat=sat?.39:.15,cloud=true,night=true,rock=false,phase=58,pending=0;
 async function texAt(k){
  let img=new Image();img.src=load('sphere'+k);await img.decode();if(cv!==$('globeView'))return;
  let c=document.createElement('canvas');c.width=img.width;c.height=img.height;
  let t=c.getContext('2d');t.drawImage(img,0,0);textures[k]=t.getImageData(0,0,c.width,c.height).data;c.width=c.height=1
 }
 await Promise.all([m,...(earth?[10,11]:sat?[13]:m===2?[12]:[])].map(texAt));
 if(cv!==$('globeView'))return;
 const full=narrow()?704:1000;
 function render(fast=false){
  if(cv!==$('globeView'))return;
  let w=cv.width=fast?430:full,h=cv.height=Math.round(w*.77),g=cv.getContext('2d'),R=w*(sat?.193:.329);
  let src=textures[rock?12:m],rings=textures[13],cl=textures[10],nt=textures[11];
  let c=cos(lat),s=sin(lat),spin=sat?-.33:earth?.23:-.12,ct=cos(spin),st=sin(spin),f=1-(props?.flattening_proxy||0),k=1/(f*f)-1,A=1+k*s*s;
  let sx=-sin(phase*rad)*.965926,sy=sin(phase*rad)*.258819,sz=cos(phase*rad),axisLight=sy*c+sz*s;
  let color=sun?'#ffa53b':earth?'#528ee7':m===4?'#f67b45':m===8?'#2957da':'#bba675';
  let glow=g.createRadialGradient(w/2,h/2,R*.85,w/2,h/2,R*1.53);
  glow.addColorStop(0,color+(sun?'de':'4b'));glow.addColorStop(.24,color+(sun?'72':'21'));glow.addColorStop(.43,color+(sun?'33':'06'));glow.addColorStop(1,color+'00');
  g.fillStyle='#040811';g.fillRect(0,0,w,h);g.fillStyle=glow;g.fillRect(0,0,w,h);
  let seed=5489;const rnd=()=>((seed=seed*16807%2147483647)/2147483647);
  for(let j=0;j<450;j++){let u=rnd()*w,v=rnd()*h,b=rnd();g.fillStyle='rgba(199,222,250,'+(.08+b**4*.56)+')';g.fillRect(u,v,w/950*(b+.47),w/950*(b+.47))}
  let im=g.getImageData(0,0,w,h),pixels=im.data;
  function ringIndex(r){return r>1.16&&r<2.32?4*(60*2048+Math.floor((r-1.16)*2048/1.16)):-1}
  for(let j=0;j<h;j++){
   let Y=(h*.5-j-.5)/R;
   for(let i=0;i<w;i++){
    let X=(i+.5-w*.5)/R,x=X*ct-Y*st,y=X*st+Y*ct,r2=x*x+y*y;
    if(r2>(sat?5.39:1))continue;
    let o=(j*w+i)*4,B=k*y*s*c,disc=B*B-A*(r2+k*y*y*c*c-1),z=-5;
    if(disc>=0){
     z=(Math.sqrt(disc)-B)/A;let north=c*y+s*z,forward=c*z-s*y;
     let u=(Math.atan2(x,forward)+lon)/(2*pi)+.5;u-=Math.floor(u);
     let v=.5-Math.atan2(north/(f*f),Math.sqrt(x*x+forward*forward))/pi;
     let p=4*(Math.min(719,Math.floor(v*720))*1440+Math.floor(u*1440));
     let ny=y+k*north*c,nz=z+k*north*s,len=1/Math.sqrt(x*x+ny*ny+nz*nz),mu=(sx*x+sy*ny+sz*nz)*len;
     let light=sun?.69+.54*Math.sqrt(z):.055+1.07*Math.pow(Math.max(0,mu),.48);
     if(sat&&Math.abs(axisLight)>.001){
      let t=-north/axisLight;
      if(t>0){let q=ringIndex(Math.sqrt((x+t*sx)**2+(y+t*sy)**2+(z+t*sz)**2));if(q>=0)light*=1-.66*rings[q+3]/255}
     }
     let cloudiness=earth&&cloud?cl[p]/305:0,city=earth&&night?clamp(-mu*4,0,1)*(1-cloudiness*.84):0;
     let rim=(1-nz*len)**3*Math.max(0,mu+.27);
     for(let j=0;j<3;j++){
      let day=src[p+j]*(1-cloudiness)+255*cloudiness;
      pixels[o+j]=light*day+(city?nt[p+j]*city*1.24:0)+rim*(earth?(j===0?54:j===1?141:239):m===4?78:sun?0:28)
     }
    }
    if(sat&&Math.abs(s)>.001){
     let rz=-c*y/s;if(rz<=z)continue;
     let q=ringIndex(Math.sqrt(r2+rz*rz));if(q<0)continue;
     let t=-(x*sx+y*sy+rz*sz),shadow=t>0&&r2+rz*rz-t*t<1;
     let a=rings[q+3]/255,light=shadow?.21:1.24+.27*sz;
     for(let j=0;j<3;j++)pixels[o+j]=pixels[o+j]*(1-a)+rings[q+j]*a*light
    }
   }
  }
  g.putImageData(im,0,0);g.fillStyle='#9fb8cb';g.font='500 '+Math.round(w*.021)+'px system-ui';
  g.fillText((earth?cloud?'CLOUDS ON':'CLOUDS OFF':m===2?rock?'SURFACE':'CLOUD DECK':names[m].toUpperCase()),w*.035,h-w*.035);
  g.textAlign='right';g.fillText((lat<0?'S  ':'N  ')+fmt(Math.abs(lat/rad),1)+'°',w*.965,h-w*.035);
  if(!sun)txt('phaseValue',phase+'°')
 }
 function request(fast){cancelAnimationFrame(pending);pending=requestAnimationFrame(()=>render(fast))}
 dragPlate(cv,(dx,dy)=>{lon-=dx*4;lat=clamp(lat+dy*4,-1.45,1.45);request(true)},null,()=>request(false));
 $('spinLeft').onclick=()=>{lon-=pi/6;request(false)};$('spinRight').onclick=()=>{lon+=pi/6;request(false)};
 $('globeReset').onclick=()=>globeLab();
 if(!sun){$('phase').oninput=e=>{phase=+e.target.value;request(true)};$('phase').onchange=()=>request(false)}
 for(let id of ['cloudLayer','nightLayer','rockLayer'])if($(id))$(id).onclick=e=>{if(id==='cloudLayer')cloud=!cloud;if(id==='nightLayer')night=!night;if(id==='rockLayer')rock=!rock;e.target.classList.toggle('on');request(false)};
 render()
}
