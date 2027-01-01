// Shared map, chart transforms and the reception-time controller.
let hit28=[],wave28=18,model28,base28,scene28=3,key28=14,t28=[17.62,101.73746,2026.15656,2.3,0],
 site28='earth',body28='nominal',z28=0,filter28='LS',image28='core',motion28=0,D28=414,gap28=0,zero28=2013,
 mass28=5,halo28=0,far28=761,which28=0,stars28=[],bit28={},focus28=-1;
function data28(){return model28??=load('evidence28')}
const cyan28='#69e4db',gold28='#ffce86',rose28='#f59bc5',lilac28='#b1afff';
function jpg28(k){
 if(!bit28[k]){let u=new Image();u.onload=queue;u.src=k.startsWith('m')?img27(k):load('photo28'+k);bit28[k]=u}
 return bit28[k].naturalWidth?bit28[k]:null
}
function pt28(l,b){let a=l*Math.PI/180,q=b*Math.PI/180;return [cos(q)*cos(a),cos(q)*sin(a),sin(q)]}
function init28(){
 if(base28)return;
 let d=data28(),q=d.j;
 base28=rowObjects(load('depth18').rows).map(v=>({...v,u:pt28(v.l,v.b)}));
 // Light-cone coordinates and distances update from the same models as the close views.
 stars28=[['Jupiter',266.25243,60.96859,0,1,gold28],['Gaia star',d.sky[0].l,d.sky[0].b,1642,1,cyan28],['J114356',266.25243,60.96859,0,1,rose28],['Orion 10–12',209.029,-19.30,414,2,gold28],['Andromeda',121.17424,-21.57289,761000,3,lilac28],['J0146+4914',132.108,-12.641,56.586,4,'#92c9ff'],...data29().sky.map(r=>[r.name.split(' ·')[0],r.l,r.b,r.pc,3,'#fbad98']),...data30().sky.map(r=>[r.name,r.l,r.b,r.pc,3,'#74bbff']),...data31().sky.map(r=>[r.name,r.l,r.b,r.pc,3,r.idx?gold28:cyan28]),...data32().sky.filter((r,j)=>j===0||j===4).map(r=>[r.name,r.l,r.b,r.pc,3,'#9be6da']),...data33().sky.map(r=>[r.name,r.l,r.b,r.pc,3,'#ffc87b'])].map(([name,l,b,pc,view,c])=>({name,l,b,u:pt28(l,b),pc,view,c}));
 stars28[3].u=pt28(d.sky[2].l,d.sky[2].b);
}
function time28(m){return new Date(Date.UTC(2027,11,7,4)+Math.round(m*60)*1000).toISOString().slice(11,19)}
function lerp28(a,t){
 let i=Math.floor(clamp(t,0,a.length-1)),r=a[i],b=a[Math.min(i+1,a.length-1)];
 return r.map((x,k)=>x+(b[k]-x)*(t-i))
}
function track28(){return data28().j.sites[site28]}
function contacts28(){return track28().trials[body28]}
function jov28(){return lerp28(track28().track,t28[1])}
function knots28(y=t28[2],mode=motion28){
 let {xy,mu,ref}=data28().o;
 return xy.map((r,i)=>r.map((v,k)=>{
  let at=v+mu[i][k]*(ref-zero28),dm=mode===0?mu[i][k]:mode===1?(mu[0][k]+mu[1][k]+mu[2][k])/3:(at-[-14.845,93.72][k])/1200;
  return at+dm*(y-ref)
 }))
}
function dist28(x){return Math.hypot(x[1][0]-x[2][0],x[1][1]-x[2][1])}
function orbits28(){return data28().g.tracks.filter(r=>r.halo===halo28&&r.distance===far28&&r.mass===mass28)}
function nav28(s,k=-1){
 stop();scene28=s;focus28=-1;if(k>=0)key28=k;else if(s)key28=[0,0,3,view29>=13?[11,12,6,13,14,16,13,4][view29-13]:view29===9?11:view29===10?6:view29===6?6:view29===7?8:4,5][s];
 if(page)go(0);if(active!==6)scale(6);else enter28();
}
function enter28(){
 init28();stop();sizes[6]=1;chosen=key28;points=stars28.concat(base28);
 $('right').classList.remove('open');$('search').placeholder='Find a name across scales';$('search').value='';html('hits','');
 [...$('scales').children].forEach((e,j)=>e.classList.toggle('on',j===6));
 $('right').scrollTop=0;
 txt('range',['EARTH  /  GALACTIC AXES  ·  LOG DISTANCE','07 DEC 2027  /  ASTROMETRIC FIELD','ORION  /  ICRS  ·  83.80565°  −5.34855°',['M31  /  RECEIVED LIGHT','M31  /  INFERRED GEOMETRY','M31  /  NEWTONIAN FIELD','LOCAL GROUP  /  GALACTOCENTRIC','REGISTERED LIGHT  /  ICRS','ROMAN  /  1098 · WFI01','M51  /  ROMAN × WEBB × PAWS','J1331  /  HUBBLE × KECK','COMMON SKY  /  ICRS','CAS A  /  WEBB GO 8527','M51  /  HYDROGEN × DUST','ROMAN  /  1084 × 1098','UDS  /  ROMAN × WEBB','CAS A  /  WEBB · 2D MOTION','UDS  /  ROMAN × WEBB × HST','M51  /  PAWS · CO(1–0)','M33  /  WEBB · GO 9622','PS J0147+4630  /  WEBB × GAIA × HST','ABELL 370  /  WEBB × WEBB','M33  /  ACIS × JVLA × WEBB','ROMAN  /  1098 · WFI09'][view29],'GAIA DR3  /  GO 9294'][scene28]);
 txt('title',['One sky, different times','Jupiter crosses a quasar','Will the knots meet?',rule29(),'One star, two studies'][scene28]);
 html('caption','<div id="routes28">'+['3D map','Jupiter','Orion','M31','Star'].map((s,i)=>'<button '+(i===scene28&&!(i===3&&view29>3)?'class=on':'')+' onclick="'+(i===3?'mode29(0)':'nav28('+i+')')+'">'+s+'</button>').join('')+'</div>');
 txt('toggle','Model');home();size();clock28();panel28()
}
function choose28(i){
 if(i<0)return;
 if(i>=200000&&scene28===3){pick29=i-200000;panel29();return}
 if(i===14||i===15||i===16)return mode29(i===16?18:17);
 if(i===12||i===13)return mode29(i===12?14:16);
 if(i===11&&wavePair32>=8)return mode29(13);
 if(i===10||i===11)return mode29(9);
 if(i===4)return mode29(0);
 if(i===6)return mode29(6);
 if(i===8||i===9)return mode29(7);
 if(i===7)return toggle29(i-6);
 if(i<6)return nav28(stars28[i].view,i);
 let r=points[i];if(!r)return;
 if(scene28!==0)nav28(0);
 focus28=i;t28[0]=17.62;clock28();panel28();
 if(narrow())$('right').classList.add('open')
}
function clock28(){
 $('timebox').classList.toggle('bar29',scene28===3&&view29!==3);
 if(scene28===3&&view29!==3){html('timebox',menus29());return}
 let s=scene28,limits=[[.15,17.62,.01],[0,180,.01],[2007,2120,.001],[0,5,.005],[0,1,1]][s];
 html('timebox','<button id=play aria-label="Animate model">▶</button><input aria-label="Path clock" id=epoch28 type=range min="'+limits[0]+'" max="'+limits[1]+'" step="'+limits[2]+'" value="'+t28[s]+'"><b id=stamp28></b>');
 $('epoch28').oninput=e=>{stop();at28(+e.target.value)};
 $('play').onclick=()=>{if(playing)return stop();playing=true;txt('play','Ⅱ');timer=setInterval(()=>{let x=t28[s]+[.055,.65,.34,.015,1][s];at28(x>limits[1]?limits[0]:x)},s===4?1450:65)};
 at28(t28[s])
}
function at28(t){
 let s=scene28;t28[s]=t;$('epoch28').value=t;
 txt('stamp28',[interval18(10**t28[0]),time28(t28[1])+' UTC',t28[2].toFixed(2),t28[3].toFixed(2)+' Gyr',t28[4]?'Geometric · v27':'Parallax · v24'][s]);
 if($('read28'))live28();queue()
}
function refresh28(){stop();if(scene28===3&&view29!==3)return panel29();panel28();at28(t28[scene28])}
function act28(a,f,on=false){return '<button class="'+(on?'on':'')+'" onclick="'+f+'">'+a+'</button>'}
function list28(a,c,f){return '<div class=opts28>'+a.map(([v,l])=>act28(l,f+'='+ (typeof v==='string'?"'"+v+"'":v)+';refresh28()',c===v)).join('')+'</div>'}
function jumpto28(i){stop();at28(contacts28()[i])}
function panel28(){
 if(scene28===3&&view29!==3)return panel29();
 let {j,o,g}=data28(),r=points[focus28],s=scene28,z=j.models[z28],m=orbits28(),h=m[which28],track=track28(),t=contacts28(),k=o.closest[2],sub='';
 let seg=(a,b)=>'<div class=note28><b>'+a+'</b>'+b+'</div>';
 let go=(i,n)=>act28(n+' ↗','openField('+i+')');
 if(!s){
  sub=r?seg('Catalog position · '+r.name,r.ra.toFixed(5)+'°, '+r.dec.toFixed(5)+'° ICRS<br>'+Number((10**r.lp).toPrecision(5)).toLocaleString('en-US',{maximumSignificantDigits:5})+' pc · '+interval18(10**r.lt)+' of travel<br>Original layer · '+r.source+' / '+r.idx)+act28('Return to paths','focus28=-1;refresh28()'):
   seg('Follow a ray','Rotate the map or tap a label. The slider limits travel time. Colored points mark catalog directions. Rings mark factors of 100 of distance in the Galactic plane.')+
   act28('Jupiter → star → quasar','nav28(1)',true)+seg('One direction, three clocks','Follow the planet in minutes, the control star in millennia and a quasar in billions of years. Switch redshifts to move the source along its ray.')+
   list28([[0,'Sloan'],[1,'Gaia trial']],z28,'z28')+
   act28('Four paths','mode29(17)')+act28('Dragon arc','mode29(18)')+act28('Remnant','mode29(19)')+act28('Later window','mode29(20)')+
   act28('Wave fronts','mode29(13)')+act28('Arc → redshifts','mode29(14)')+act28('M51 → spin','mode29(15)')+act28('M33 → rim','mode29(16)')+act28('Cas A → echo','mode29(9)')+act28('New fields →','mode29(12)')+act28('Orion → motion & depth','nav28(2)')+act28('Andromeda → gravity','mode29(0)')+act28('M51 → gas','mode29(6)')+act28('J1331 → lens','mode29(7)')+act28('Roman → rhythm','mode29(5)')+act28('Two names → one star','nav28(4)');
  sub+=seg('Frame & limits','Earth at center. Radii use log parsecs from 10⁻⁸ pc, comoving at high z. Catalog reference epochs differ. Jupiter uses the selected 2027 track. Rays show directions, never physical connections.')+go(64,'Light horizons')
 }
 if(s===1){
  sub=seg('Prediction · select observer','JPL Horizons × Gaia-CRF3 · 2027<br>175.984815°, +2.998530° ICRS')+
   list28([['earth','Earth center'],['palma','La Palma'],['green','Greenwich'],['denver','Denver']],site28,'site28')+
   '<div class=opts28>'+['Ingress','Nearest','Exit'].map((a,i)=>act28(a,'jumpto28('+i+')')).join('')+'</div>'+
   list28([['nominal','Oblate'],['sphere','Sphere'],['old','SDSS aim'],['high','+300 km']],body28,'body28')+
   seg('Predicted limb · UTC',time28(t[0])+' – '+time28(t[2])+'<br>'+t[3].toFixed(3)+'″ minimum · '+Math.round((t[0]-track.trials.nominal[0])*60)+' s ingress shift. Geometric estimates only. Glare, refraction and atmospheric opacity are unresolved.')+
   list28([['LS','Legacy grz'],['PS','PS1 gri']],filter28,'filter28')+
   seg('Detected · Sloan DR17','4766 / 55677 / 170 · 2 nm bins<br>The break near 403 nm favors Sloan. Change the line identifications below.')+
   '<canvas id=spec28 width=504 height=224></canvas>'+list28([[0,'z 3.417'],[1,'z 1.862 ⚠']],z28,'z28')+
   seg('Emission · Planck18',z.look.toFixed(3)+' Gyr ago · age '+z.age.toFixed(3)+' Gyr. '+(z.pc/1e9).toFixed(3)+' Gpc comoving · '+(z.da/1000).toFixed(3)+' Gpc angular diameter. Redshift leaves the local crossing unchanged. Gaia QSOC flag 27.')+act28('See this depth on map','nav28(0)')+
   seg('Check the foreground','The star 29″ north is 1,642 pc away (1,584–1,710). Its closest separation is '+track.trials.star[3].toFixed(1)+'″. It stays clear. Test contact times with a site-specific ephemeris.')+
   go(43,'Earlier circular estimate')+go(50,'Original spectrum')
 }
 if(s===2){
  sub=seg('Test the geometry','Rings show extrapolations from Gemini. The underlying images stay fixed. Scrub reception year or jump to an epoch.')+
  '<div class=opts28>'+[[o.ref,'Webb ’22'],[o.epochs[3].year,'GO 7782'],[2026.77,'Roman'],[k.year2013+zero28-2013,'Minimum¹']].map(([x,n])=>act28(n,'stop();at28('+x+')')).join('')+'</div>'+
  list28([[0,'Vectors'],[1,'Shared drift'],[2,'Radial']],motion28,'motion28')+
  list28([['core','Sky'],['space','Rotate in 3D'],['split','Compare']],image28,'image28')+
  seg('Hold the sky fixed','Line-of-sight gap 11–12 · trial AU. In 3D, 12 is placed behind 11. Knot 10 has no assigned depth.')+list28([[0,'0'],[500,'500'],[2000,'2,000']],gap28,'gap28')+
  seg('Distance · pc','Gaia field median 395 (16–84% span 375–409) for 131 stars. No knot membership assigned.')+
  list28([[414,'Bally 414'],[395,'Field 395'],[390,'390']],D28,'D28')+
  seg('Received light · fixed pixels','North up, east left. Independent stretches. Mauve masks mark missing Roman samples. Compare places F162M at left and F158 at right on the WCS grid. White circles show the alternative drift.')+
  list28([['core','Webb color'],['oj162','F162M'],['oj182','F182M'],['oj212','F212N'],['gas','Gas color'],['o1581','Roman F158'],['o2130','F213'],['finger','68″ field']],image28,'image28')+
  seg('What could falsify it?','Webb F162M revisit on 27 Feb 2026 predicts 0.119″ contraction versus zero for shared drift. Re-register on stars once public. Roman F158 tie scatter reaches 0.19″ in declination. No secure motion from these mixed bands.')+
  seg('¹ Pair 11/12 · vector model','0.239″ projected minimum. Stress trials span 0.036–1.017″. Try a different reference year for the published coordinates.')+
  list28([[2013,'2013'],[2007,'2007']],zero28,'zero28')+go(4,'Original Orion')+go(32,'Jet directions')
 }
 if(s===3){
  let b=g.spread.find(x=>x.sample===h.sample&&x.mass===mass28&&x.halo===halo28);
  sub='<div class=opts28>'+menus29()+'</div>'+seg('Spin × orbit',pole29().p.angle.toFixed(1)+'° · Changing the disk tilt leaves this orbit fixed.')+seg('Inferred · Gaia samples','The tracks start from one Andromeda position. Select which stellar sample sets its speed.')+
  list28([[0,'Full'],[1,'Supergiants']],which28,'which28')+
  seg('Total mass · 10¹² suns','Two point masses · first approach only')+list28([[2,'2'],[3,'3'],[5,'5']],mass28,'mass28')+
  list28([[0,'Disk'],[1,'Halo']],halo28,'halo28')+list28([[761,'761 kpc'],[784,'784 kpc']],far28,'far28')+
  seg('Prediction · '+h.sample,h.speed.toFixed(1)+' km/s transverse · '+(h.bound?'bound':'unbound')+'<br>'+h.peri.toFixed(1)+' kpc minimum at '+h.time.toFixed(2)+' Gyr.'+(h.cross300?' Inside 300 kpc after '+h.cross300.toFixed(2)+' Gyr.':' Never inside 300 kpc.'))+
  act28('Jump to first minimum','stop();at28('+h.time+')')+
  seg('Stability check',far28===761?'30,000 draws · central 68% of minima '+b.p16.toFixed(1)+'–'+b.p84.toFixed(1)+' kpc. '+(b.bound*100).toFixed(1)+'% bound, '+(b.under300*100).toFixed(2)+'% pass inside 300 kpc. Input sensitivity only.':'784 kpc is a distance stress case. Switch to 761 for uncertainty draws.')+
  seg('Received vs projected','Light travel ≈ '+(far28*.00326156).toFixed(2)+' Myr. Forecast uses the inherited state at t = 0, with no retarded-state correction. Extended halos, friction, M33 and LMC can alter the approach. Test the two proper motions with independent tracers.')+
  go(73,'Earlier 2.5 Gyr paths')+go(80,'Satellite residuals')
 }
 if(s===4){
  sub=seg('Identity · one direction','ICRS 26.64894°, +49.24524°<br>J0146+4914 = ATO J026.6489+49.2452. Both studies point at GO 9294. The separation of catalog directions is under 5 mas.')+
  seg('Distance convention','Switch between the v24 inverse parallax and the v27 geometric distance. The same angular aperture subtends a different length. These are alternative estimates for one target.')+
  list28([[7.7,'7.7 µm'],[18,'18 µm']],wave28,'wave28')+seg('Webb MIRI · 12 Dec 2025','Matched width · 1.2″ radius. The two filters were observed sequentially. The physical aperture changes with distance. It does not measure source size.')+go(98,'v24 image')+go(117,'v27 infrared slope')+act28('Return to map','nav28(0)')
 }
 html('detail','<div id=read28></div>'+sub+'<p class=ref28>Parallax · Aaron South<br>Evidence · '+['paths28','contacts28 / lines28','epochs28 / anchors28','encounter28','time_atlas27'][s]+' · research-data/v28</p>');
 if(s===1)spectrum28(z);
 let files=[['README.md','All paths'],['contacts.csv','Contacts'],['epochs.csv','Knot forecasts'],['gravity.csv','Orbits'],['../v27/photometry.csv','MIRI photometry']][s];
 let method=['README.md','limb28.py','knots28.py','gravity28.py','../v27/miri27.py'][s];
 let link=(path,label)=>'<a rel="noopener" target="_blank" href="https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v28-data/research-data/v28/'+path+'">'+label+' ↗</a>';
 $('detail').insertAdjacentHTML('beforeend','<small>'+link(...files)+' · '+link(method,'Method')+' · '+link(s===4?'../v27/products.csv':'products.csv','Inputs')+'</small>');live28();queue()
}
function live28(){
 let {j}=data28(),t=t28[scene28],u=jov28(),k=knots28(),d=dist28(k),r=orbits28()[which28],text='';
 switch(scene28){
 case 0:text='Light travel limit<br><strong>'+interval18(10**t)+'</strong><br>Quasar · '+j.models[z28].look.toFixed(3)+' Gyr ago';break;
 case 1:text='<strong>'+time28(t)+' UTC</strong><br>Jupiter · '+u[6].toFixed(3)+' AU · '+u[7].toFixed(2)+' light min<br>'+(site28==='earth'?'Earth center':'Altitude '+u[5].toFixed(1)+'°'+(u[5]<0?' · below horizon':''));break;
 case 2:text='11 → 12 · '+d.toFixed(3)+'″ on sky<br><strong>'+Math.round(Math.hypot(d*D28,gap28))+' AU in 3D trial</strong><br>'+Math.round(D28*d)+' AU projected · '+gap28+' AU deep<br>Emission ≈ '+Math.round(D28*3.26156)+' years before reception';break;
 case 3:text='<strong>'+Math.round(Math.hypot(...lerp28(r.path,Math.min(1,t/r.time)*100)))+' kpc</strong> · '+r.sample+'<br>'+(t>=r.time?'Stopped at first minimum':'Projected +'+t.toFixed(2)+' Gyr');break;
 case 4:let pc=t?56.586:56.677682;text='<strong>'+pc.toFixed(3)+' pc</strong><br>1.2″ spans '+(1.2*pc).toFixed(3)+' AU · '+(pc*3.26156).toFixed(2)+' light-years';break
 }
 html('read28',text)
}
function spectrum28(z){
 let c=$('spec28').getContext('2d');c.fillStyle='#061021';c.fillRect(0,0,504,224);
 const X=x=>18+.68*(x-350);c.strokeStyle=cyan28;c.lineWidth=2;c.beginPath();
 for(let [n,f] of data28().j.spectrum)c.lineTo(X(n),clamp(185-f*16,26,195));c.stroke();
 c.font='20px system-ui';for(let [name,x] of Object.entries({edge:z.edge,...z.lines})){
 if(x<350)continue;c.fillStyle=gold28;c.fillRect(X(x),37,1.5,153);c.fillText(name,X(x)-17,27)}
 c.fillStyle='#aabbd4';c.fillText('350                  700               1030 nm',15,217)
}
function draw28(){
 let c=ctx,m=narrow(),w=m?W:2*CX-20,top=m?101:120,bottom=H-(m?104:innerWidth<1000?112:82),h=Math.max(126,bottom-top),
 X=w*.5+pan[0],Y=(top+bottom)/2+pan[1],L=Math.min(w*.91,h)*zoom,s=scene28,{j,o}=data28();
 c.clearRect(0,0,W,H);places=[];c.save();c.beginPath();c.rect(0,top-6,w,h+12);c.clip();
 function label(x,y,a,col='#d2e4f4',sz=13,al='left'){
  c.save();c.textAlign=al;c.font='550 '+sz+'px system-ui';c.lineWidth=4;c.strokeStyle='#050c18dd';c.strokeText(a,x,y);c.fillStyle=col;c.fillText(a,x,y);c.restore()
 }
 function line(x,y,u,v,col,t=1,dash=[]){
  c.beginPath();c.strokeStyle=col;c.lineWidth=t;c.setLineDash(dash);c.moveTo(x,y);c.lineTo(u,v);c.stroke();c.setLineDash([])
 }
 function dot(x,y,r,k,fill=true){c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.lineWidth=1.5;if(fill){c.fillStyle=k;c.fill()}else{c.strokeStyle=k;c.stroke()}}
 function halo(x,y,col,r=5){let a=c.createRadialGradient(x,y,0,x,y,r*4);a.addColorStop(0,col+'ad');a.addColorStop(1,col+'00');dot(x,y,r*4,a);dot(x,y,r,col);dot(x,y,1.6,'#fff')}
 function proj(v,r=1){
  let [x,y,z]=v,a=x*cos(az)-y*sin(az),b=x*sin(az)+y*cos(az);
  return [X+a*r,Y-(b*sin(tilt)+z*cos(tilt))*r,b*cos(tilt)-z*sin(tilt)]
 }
 function ring(r,k){
  c.beginPath();for(let i=0;i<=100;i++){let a=i*Math.PI/50,q=proj([cos(a),sin(a),0],r);c.lineTo(q[0],q[1])}c.strokeStyle=k;c.lineWidth=1;c.stroke()
 }
 function chip(x,y,str,col){
  c.font='600 12px system-ui';let b=c.measureText(str).width+18;
  c.fillStyle='#07111ee6';c.beginPath();c.roundRect(x-b/2,y-15,b,25,8);c.fill();label(x,y+2,str,col,12,'center')
 }
 function pic(k,size){let u=jpg28(k);if(u)c.drawImage(u,X-size/2,Y-size/2,size,size)}
 if(s===0){
  let cap=t28[0],R=L*.47,u=jov28(),z=j.models[z28],q=stars28;
  // Astrometric direction in the small tangent plane; the overlay resolves the arcsecond offsets.
  q[0].pc=u[6]/206264.806;q[2].pc=z.pc;q[3].pc=D28;q[4].pc=far28*1000;q[5].pc=t28[4]?56.586:56.677682;
  function F(p){return R*(8+p)/18}
  for(let i=-6;i<=10;i+=2)ring(F(i),i%4===0?'#75bdcf55':'#75bdcf28');
  for(let i=0;i<12;i++){let v=proj([cos(i*Math.PI/6),sin(i*Math.PI/6),0],R);line(X,Y,v[0],v[1],'#6fb2c429')}
  for(let i=0;i<base28.length;i+=(busy?3:1)){
   let r=base28[i];if(r.lt>cap||r.source==='tour'&&[5,17,20].includes(r.idx))continue;
   let [x,y,d]=proj(r.u,F(r.lp));if(x<0||x>w||y<top||y>bottom)continue;
   let a=(d<0?1.15:1.7)*(r.source==='tour'?2:1);
   c.fillStyle=colors18[r.zone]+(d<0?'75':'b8');c.fillRect(x,y,a,a);if(!busy)places.push([x,y,17+i,1])
  }
  let used=[[X-45,Y+10,75]];hit28=[];
  function anchor(r,i,xy,txt,tag,col){
   let [x,y]=xy;line(X,Y,x,y,col+'c9',1.4);halo(x,y,col);places.unshift([x,y,i,19]);
   if(!labels||x<0||x>w||y<top||y>bottom)return;
   let len=Math.max(txt.length,tag.length)*(m?6.6:8.2)+10,dy=m?19:28;
   let a=clamp(x+(x<X?-len-19:19),10,w-len-6),b=clamp(y+(y<Y?-dy:dy),top+15,bottom-18);
   for(let tryN=0;tryN<12&&used.some(([u,v,l])=>Math.abs(b-v)<36&&a<u+l&&a+len>u);tryN++)b=top+15+(b-top+25)%(h-35);
   used.push([a,b,len]);hit28.push([a,b,len,i]);line(x,y,a+len*.38,b-4,col+'99');label(a,b,txt,col,m?12:15);label(a,b+15,tag,'#c4d7ea',m?10:12)
  }
  let ep=data30().lens.epochs[cos30];q[6].pc=dist30*1e6;q[8].pc=ep.lens[1]*1e6;q[9].pc=ep.source[1]*1e6;
  q[10].pc=D31;
  let echo32=wavePair32>=8?data32().sky[wavePair32===8?5:6]:data31().sky[1];
  Object.assign(q[11],{pc:wavePair32>=8?delay32().d:sheet31().d,name:echo32.name,u:pt28(echo32.l,echo32.b)});
  let p32=data32().sky[knot32],set32=depth32();
  Object.assign(q[12],{pc:set32[1][1]*1e6,u:pt28(p32.l,p32.b),name:p32.name});
  q[7].pc=q[13].pc=triD32*1000;
  let tags=[u[7].toFixed(1)+' min','5,356 yr',z.look.toFixed(2)+' Gyr',D28+' pc',(far28*.00326156).toFixed(2)+' Myr',q[5].pc.toFixed(2)+' pc',(dist30*3.26156).toFixed(1)+' Myr',(triD32*.00326156).toFixed(2)+' Myr',ep.lens[0].toFixed(2)+' Gyr',ep.source[0].toFixed(2)+' Gyr',D31+' pc',q[11].pc.toFixed(1)+' pc',set32[0][1].toFixed(2)+' Gyr',(triD32*.00326156).toFixed(2)+' Myr'];
  for(let i of [2,1,0,3,4,5,6,7,8,9,10,11,12,13,14,15,16]){let r=q[i];if(i>=14)tags[i]=(data33().sky[i-14].seconds/31557600e9).toFixed(2)+' Gyr';if(Math.log10(i>=14?data33().sky[i-14].seconds:i===12?set32[0][1]*31557600e9:i>=8&&i<10?ep[i===8?'lens':'source'][0]*31557600e9:i===2?z.look*31557600e9:r.pc*102927125)>cap)continue;
   anchor(r,i,proj(r.u,F(Math.log10(r.pc))),r.name,tags[i],r.c)}
  halo(X,Y,'#ffffff',3);if(labels)label(X-8,Y+14,'Earth','#fff',11,'right');
  if(focus28>=17){let r=points[focus28];if(r.lt<=cap)anchor(r,focus28,proj(r.u,F(r.lp)),r.name,interval18(10**r.lt),'#ffffff')}
  chip(w/2,bottom-16,m?'Tap a path  ·  drag to orbit':'Drag to orbit   /   choose a bright label   /   scrub the light limit',cyan28)
 }else if(s===1){
  let k=L/(361*.23),[e,n,a,b,pa,alt]=jov28(),x=X-e*k,y=Y-n*k;
  pic(filter28,L);let off=body28==='old'?j.old:[0,0],qx=X-off[0]*k,qy=Y-off[1]*k;
  c.save();c.setLineDash([4,5]);c.beginPath();for(let [u,v] of track28().track)c.lineTo(X-u*k,Y-v*k);c.strokeStyle=gold28;c.lineWidth=1.5;c.stroke();c.restore();
  if(body28==='sphere')b=a;if(body28==='high'){b+=a*300/71492;a*=1+300/71492}
  a*=k;b*=k;c.save();c.translate(x,y);c.rotate(-pa*Math.PI/180);
  c.beginPath();c.ellipse(0,0,a,b,0,0,Math.PI*2);c.clip();
  let grad=c.createLinearGradient(0,-b,0,b);['#795942','#dabd99','#a05d38','#efd4b3','#f9e5c8','#bc744f','#efc697','#9d795b','#47352b'].forEach((v,i)=>grad.addColorStop(i/8,v));c.fillStyle=grad;c.fillRect(-a,-b,a*2,b*2);
  for(let i=-27;i<28;i++){let t=i/28*b;c.fillStyle=i%3?'#49231f1c':'#fff7ce40';c.fillRect(-a,t,2*a,b/43)}
  grad=c.createRadialGradient(-a*.25,-b*.28,.1*a,0,0,a);grad.addColorStop(0,'#fff4d91c');grad.addColorStop(.72,'#160e110f');grad.addColorStop(1,'#090516b0');c.fillStyle=grad;c.fillRect(-a,-b,2*a,2*b);c.restore();
  c.beginPath();c.ellipse(x,y,a,b,-pa*Math.PI/180,0,Math.PI*2);c.lineWidth=1.5;c.strokeStyle=gold28;c.stroke();
  dot(qx,qy,8,rose28,false);line(qx-13,qy,qx+13,qy,rose28);line(qx,qy-13,qx,qy+13,rose28);
  let sx=X-j.control[0]*k,sy=Y-j.control[1]*k;dot(sx,sy,12,cyan28,false);
  if(labels){
   label(qx+12,qy-10,'J114356',rose28);label(sx+17,sy+4,'Gaia star',cyan28);
   label(x,y+b+16,'Jupiter · model',gold28,12,'center');
   label(12,top+14,'N ↑   E ←');line(14,bottom-17,14+10*k,bottom-17,'#fff',2);label(14,bottom-25,'10″')
  }
  let t=contacts28(),inDisk=t28[1]>=t[0]&&t28[1]<=t[2];
  chip(w/2,bottom-11,(inDisk?'Behind limb':'Outside limb')+' · '+(site28==='earth'?'Earth center':alt.toFixed(1)+'° altitude'),inDisk?gold28:cyan28)
 }else if(s===2){
  let wide=image28==='finger',k=L/(wide?68.04:16.04),t=t28[2],a=knots28(),sep=dist28(a)*D28;
  if(image28==='space'){
   // Pair midpoint frame. The easting axis runs left in the unrotated view.
   let scale=L*.76/Math.max(2000,sep,gap28),dx=(a[2][0]-a[1][0])*D28,dy=(a[2][1]-a[1][1])*D28;
   for(let i of [250,500,750,1000])ring(i*scale,'#7bc8ee45');
   let A=proj([dx/2,-dy/2,-gap28/2],scale),B=proj([-dx/2,dy/2,gap28/2],scale),P=proj([-dx/2,dy/2,-gap28/2],scale);
   line(...A.slice(0,2),...P.slice(0,2),cyan28,2,[6,3]);line(...P.slice(0,2),...B.slice(0,2),rose28,2,[6,3]);line(...A.slice(0,2),...B.slice(0,2),gold28,2);
   for(let [q,r,n] of [[A,cyan28,'11'],[B,rose28,'12']]){
    halo(q[0],q[1],r,7);label(q[0]+10,q[1]+(n==='11'?17:-9),n,r,16)
   }
   label(14,top+18,'Pair midpoint  /  250 AU rings · drag to orbit',cyan28,12);
   label(14,top+40,'Sky '+Math.round(sep)+' AU  /  assumed depth '+gap28+' AU',rose28,12);
   chip(w/2,bottom-15,'Model separation  ·  '+Math.round(Math.hypot(sep,gap28))+' AU',gold28);
   c.restore();return
  }
  if(image28==='split'){
   pic('oj162',L);c.save();c.beginPath();c.rect(X,0,W,H);c.clip();pic('o1581',L);c.restore();line(X,Y-L/2,X,Y+L/2,cyan28,1)
  }else pic(image28,L);
  let pos=([e,n])=>[X-e*k,Y-n*k],old=knots28(o.ref),end=knots28(2119),cmp=knots28(t,motion28?0:1);
  for(let i of [0,1,2]){
   let [x,y]=pos(a[i]),[u,v]=pos(old[i]),[e,n]=pos(end[i]),[f,g]=pos(cmp[i]),col=[gold28,cyan28,rose28][i];
   line(u,v,e,n,col+'a1',1,[4,4]);line(u,v,x,y,col,1.8);dot(f,g,4,'#d7e2fa',false);
   dot(x,y,7,col,false);if(labels)label(x+(i===1?-25:9),y+(i===2?-10:14),String(i+10),col,14)
  }
  let roman=image28.startsWith('o1')||image28==='o2130';
  label(14,top+16,(image28==='split'?'Webb ’22  |  Roman ’26':(roman?'Roman 2026':'Webb 2022')+'  /  '+image28)+'  ·  N ↑  E ←','#f0e8d8',12);
  // Local Euclidean section, independent of the image's angular scale.
  let u=17,v=bottom-32,r=Math.min(114,w*.27)/Math.max(1200,sep,gap28),x=u+sep*r,y=v-gap28*r;
  c.fillStyle='#061022cf';c.fillRect(7,bottom-(v-y)-68,Math.min(144,w*.36),68+v-y);
  line(u,v,x,v,cyan28);line(x,v,x,y,rose28);line(u,v,x,y,gold28,2);dot(u,v,3,cyan28);dot(x,y,3,rose28);
  label(u,v+18,'Sky × depth · AU','#d5e7fb',11);label(u,y-12,Math.round(Math.hypot(sep,gap28))+' AU',gold28,13);
  chip(w*.69,bottom-14,'11–12  ·  '+dist28(a).toFixed(3)+'″',cyan28)
 }else if(s===3&&view29!==3){
  draw29(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip);
 }else if(s===3){
  let R=L*.47/810;X+=L*.02;Y+=L*.02;
  for(let i=100;i<=800;i+=100)ring(i*R,i===300?'#ffca82c9':'#85c9ea45');
  dot(X,Y,300*R,'#ffca8266',false);halo(X,Y,gold28,6);label(X-10,Y-12,'Milky Way',gold28,12,'right');
  orbits28().forEach((r,i)=>{
   let f=Math.min(t28[3]/r.time,1)*100,col=i?cyan28:lilac28;
   for(let j=1;j<r.path.length;j++){
    let [a,b]=proj(r.path[j-1],R),[x,y]=proj(r.path[j],R);line(a,b,x,y,col+(j<=f?'ff':'80'),which28===i?3:1.5)
   }
   let [a,b]=proj(r.path[0],R);if(!i){dot(a,b,4,'#fff');label(a+(a>w-110?-10:8),b-14,'M31 · initial','#fff',12,a>w-110?'right':'left')}
   let [x,y]=proj(lerp28(r.path,f),R);halo(x,y,col,which28===i?6:4);
   if(labels)label(x+(i?-12:12),y+(i?20:-14),r.sample,col,13,i?'right':'left')
  });
  chip(w/2,bottom-12,'Gold circle  ·  300 kpc test radius',gold28)
 }else{
  let v=t28[4],pc=v?56.586:56.677682;
  pic('m'+wave28,L);
  dot(X,Y,L*1.2/9.68,cyan28,false);
  label(X,Y-L*.38,'J0146+4914  ·  '+pc.toFixed(3)+' pc','#fff',16,'center');
  chip(w/2,Y+L*.4,wave28+' µm  ·  '+(wave28===18?152.429:75.651)+' µJy  ·  '+(pc*1.2).toFixed(3)+' AU',gold28)
 }
 c.restore()
}
