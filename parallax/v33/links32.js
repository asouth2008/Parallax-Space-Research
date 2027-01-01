// Parallax · Aaron South. ICRS display, x west and y south.
let cache32,waveView32=0,wavePair32=0,knot32=0,hubble32=0,band32=0,lens32=1,sigma32=200,spinView32=0,inc32=22,side32=1,rim32=0,triD32=809;
let blink32=0,flip32=0;
function step32(){
 clearInterval(blink32);blink32=0;
 if(view29===13&&waveView32===5&&active===6&&scene28===3){
  flip32=0;
  blink32=setInterval(()=>{
   if(view29!==13||waveView32!==5||active!==6||scene28!==3||page){clearInterval(blink32);return}
   flip32=1-flip32;queue()
  },850)
 }
}
function data32(){return cache32??=load('evidence32')}
function depth32(k=knot32){return data32().depth.rows[k][hubble32?'alt':'base']}
function disk32(){
 let v=data32().flow.fits[0].A/sin(inc32*Math.PI/180),r=dist30*1e6*20/206264.806;
 return {v,r,mass:v*v*r/.00430091}
}
function delay32(){
 let a=data32().rays[wavePair32],D=D31,t=a.t,u=a.theta;
 function pos(th,yr){let q=(yr-event31)*.30660139,d=q*(2*D+q)/(2*(q+D*(1-cos(th))));return {q,d,z:D-d*cos(th),r:d*sin(th)}}
 let x=pos(u,t),j=pos(u+1e-7,t),k=pos(u,t+.01),v=a.rad*365.25/a.days/206264.806,w=a.perp*365.25/a.days/206264.806;
 let p=(k.z-x.z)*100,r=(k.r-x.r)*100,g=((j.z-x.z)*1e7+p*v/(v*v+w*w))/((j.r-x.r)*1e7+r*v/(v*v+w*w)),f=(p-g*r)*w/((v*v+w*w)*x.d);
 let b=D-x.z,q=x.q+a.days*.30660139/365.25;
 return {...x,a,g,f,angle:Math.atan(Math.hypot(g,f))*180/Math.PI,flat:206264.806*(Math.acos(2*b*(D+q)/((D+q)**2+b*b-x.z*x.z))-u)}
}
function panel32(){
 step32();
 let d=data32(),f=(v,n=2)=>v.toFixed(n),s=(a,b)=>'<div class=note28><b>'+a+'</b>'+b+'</div>',o=list28,go=(a,b)=>act28(a,'mode29('+b+')'),r,b,files;
 if(view29===13){
  let x=delay32(),a=x.a,h=a.sc;
  r=a.name+' · '+a.utc.slice(0,10)+' → '+a.utc2.slice(5,10)+'<br><strong>'+f(a.rad,3)+'″ outward · '+f(a.perp,3)+'″ across</strong><br>Shift of light over '+f(a.days)+' days';
  b=o([[0,'October'],[6,'December'],[8,'Maki'],[10,'Luna']],wavePair32,'wavePair32')+o([[0,'Compare'],[1,'First'],[2,'Last'],[5,'Blink'],[4,'Vectors'],[3,'Sheet']],waveView32,'waveView32')+
  s('A moving pattern','ICRS '+f(a.ra,6)+'°, +'+f(a.dec,6)+'°. Webb F444W · GO 8527. Matched '+a.reg.n+' stars in the short band. Cyan follows the 2D fit. Gold shows the earlier 17.9 mas/day outward rule. Positive across is 90° clockwise from outward on this east-left view.')+
  s('How well do the images agree?','Fixed '+f(h.static,3)+' · outward '+f(h.emp,3)+' · 2D fit '+f(h.free,3)+'. Outward beats fixed in '+a.wins[0]+'/16 tiles. '+(wavePair32>=8?'The motion varies by patch. Avoid a single tilt for this field.':'The October vector predicts the December displacement to 0.016″. December reuses the earlier pair.'))+
  s('Two legs of the light path','Direct flash arrival year and source distance move the dust in 3D. The path through dust is '+f(x.q,1)+' pc longer. Dust sits '+f(Math.abs(x.z),1)+' pc '+(x.z<0?'behind':'in front of')+' the source and '+f(x.r,1)+' pc to the side.')+
  o([[1660,'1660'],[1680,'1680'],[1700,'1700']],event31,'event31')+o([[3100,'3.1 kpc'],[3400,'3.4 kpc'],[3700,'3.7 kpc']],D31,'D31')+
  s('Model vs data','A sky-parallel sheet predicts '+f(x.flat,3)+'″ outward. '+(wavePair32<8?'If the pattern moves normal to its contours, a local plane tilted '+f(x.angle,1)+'° could reproduce the vector. Tangential texture or multiple sheets break uniqueness.':'A single plane is poorly constrained here. The wireframe is only a trial.'))+
  s('Next independent Greebo check','From Dec 28 to Jan 13, test 0.325″ south and 0.065″ east against 0.278″ radial and zero. Observation 051 remained restricted on Jan 1, 2027.')+go('Earlier echo clock',9)+go('From shifts to velocities',15);
  files=['rays.json','tiles32.csv','rays32.py','angles32.py','status.csv']
 }else if(view29===14){
  let a=d.depth.rows[knot32],z=depth32(),p=depth32(knot32===2?2:0)[lens32===1?3:4];
  r='UDS '+a.tag+' · '+a.grism+'<br><strong>z ≈ '+f(a.z_best,3)+' · '+f(z[0][1])+' Gyr ago</strong><br>'+f(z[1][1]/1000)+' Gpc comoving · '+f(z[2],1)+' kpc per arcsec';
  b=o([[0,'A'],[1,'B'],[2,'C'],[3,'D']],knot32,'knot32')+o([[0,'Webb'],[1,'Medium'],[2,'Roman'],[3,'Hubble'],[4,'Depth'],[5,'Ring']],band32,'band32')+
  s('Follow the curved group',f(a.ra,7)+'°, '+f(a.dec,7)+'° ICRS · corrected offset '+f(a.corrected,3)+'″. '+['Webb F444W / F200W / F090W','Webb F360M / F210M / F140M','Roman F146 · three detectors','Hubble F140W · 2011','Lookback and 95% catalog ranges','An illustrative spherical lens'][band32]+'. Aperture F444W/F200W ≈ '+f(a.sed[12]/a.sed[5])+'.')+
  s('A redshift estimate','3D-HST joint photometry and grism fit. 95% range '+f(a.z_best_l95,3)+'–'+f(a.z_best_u95,3)+'. Integrated contamination '+f(a.int_contam,2)+'. A and C overlap at the edges. B and D lie closer to us. A simple four-copy lens would need one redshift for all four.')+
  s('Flat cosmology · H₀','70 pairs with Ωm 0.300, 67.4 with 0.315. The map and emission times follow the selected fit. These lookback times do not measure image delays.')+o([[0,'70'],[1,'67.4']],hubble32,'hubble32')+
  o([[1,'B foreground'],[3,'D foreground']],lens32,'lens32')+o([[200,'200 km/s'],[300,'300 km/s']],sigma32,'sigma32')+
  s('Could gravity bend the ray?','For '+(knot32===2?'C':'A')+' at '+f(p[0])+'″ from '+(lens32===1?'B':'D')+', a singular isothermal sphere needs σ ≈ '+Math.round(p[2])+' km/s for that critical radius. Your trial gives '+f(p[0]*(sigma32/p[2])**2)+'″. No measured dispersion or counterimage. A central halo and blending remain open.')+go('Known lens · J1331',7)+go('Wider UDS field',12);
  files=['counterparts.csv','colors32.csv','depth32.py']
 }else if(view29===15){
  let a=d.flow,x=disk32();
  r='M51 · projected amplitude 62.14 km/s<br><strong>'+f(x.v,0)+' km/s at '+inc32+'°</strong><br>20″ ≈ '+f(x.r,0)+' pc · circular trial';
  b=o([[0,'Observed'],[1,'Disk'],[2,'Residual'],[3,'Spectrum']],spinView32,'spinView32')+o([[17,'17°'],[22,'22°'],[27,'27°']],inc32,'inc32')+o([[7.59,'7.59 Mpc'],[8.4,'8.4 Mpc']],dist30,'dist30')+
  s('From gas to gravity','A spherical circular proxy gives '+f(x.mass/1e9)+' billion solar masses within 20″. We hold the projected fit fixed. Lower inclination requires higher speed. Streaming and the disk mass profile limit this inference.')+
  o([[1,'E side near'],[-1,'W side near']],side32,'side32')+
  s('Direction is conditional','The south recedes. '+(side32===1?'Counterclockwise':'Clockwise')+' on an east-left image under this near-side trial. Flipping depth preserves the Doppler map and mass proxy. Received light left about '+f(dist30*3.26156,1)+' Myr ago.')+
  s('The lane · 202.467038°, +47.201333°','CO centroid −80.84 km/s vs −59.95 predicted. Conditional noise spread ≈ 1 km/s. Nearby structure enters the fit. Relative velocities use the PAWS cube zero.')+
  s('Independent sky blocks','461 selected beams. Held-sector median absolute error 14.5 vs 57.0 km/s constant. One sector favors constant. In the northern extrapolation the error is 6.1 km/s, on one side only.')+go('Paα & CO lane',10)+go('Compare M31',1);
  files=['gas32.csv','flow.json','velocity32.py','flow32.py']
 }else{
  let a=d.shell,q=a.scores[Math.max(0,rim32-1)];
  r=rim32===4?'Roman · WFI09 · 29 Dec 2026<br><strong>Coordinate correction</strong><br>13 PSF checks · same placement':'M33 · 23.531935°, +30.774572°<br><strong>9″ ≈ '+f(triD32*9000/206264.806,1)+' pc in projection</strong><br>'+f(triD32*.00326156)+' Myr of travel if in M33';
  b=o([[0,'Context'],[1,'7.7 µm'],[2,'10 µm'],[3,'21 µm'],[4,'Roman check']],rim32,'rim32')+(rim32===4?
  s('A separate field · GO 1098','Row and column were swapped. The largest change belongs at 84.077009°, −33.602878°. The 13 prior fits are 32.13″ away. See Pulse for the corrected image. There is no secure variable here.')+
  s('Different clock','The old candidate at 136.353804°, −70.065093° has the same 254 F129 IDs. This new field cannot confirm its period.')+act28('Corrected field','pulse33=5;mode29(20)')+go('See the clock',11):
  o([[780,'780 kpc'],[809,'809 kpc'],[850,'850 kpc']],triD32,'triD32')+
  s('An apparent rim','GO 9622 · Dec 2026. The point at center may be unrelated. The 9″ ring is brighter than both adjacent bands in '+q.strong+'/12 sectors at '+['7.7','7.7','10','21'][rim32]+' µm. The 21 µm background has a visible step.')+
  s('A test for an expanding shell','The arcs do not close consistently. At 10 km/s constant expansion the angular radius would imply '+f(triD32*9000/206264.806*.09778,1)+' Myr. Test for two velocity components through the center merging at the rim. No expansion measured.')+
  s('One distance assumption','The 3D map moves the rim and the NGC 604 aperture together. Their projected separation is '+f(triD32*.001631,2)+' kpc. The two regions could have very different depths.')+act28('NGC 604','toggle29(1)'));
  files=['shell.csv','arc32.py','checksouth.csv','checksouth32.py']
 }
 let root='https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v32-data/research-data/v32/';
 html('detail','<div id=read28>'+r+'</div>'+act28('Latest paths','mode29(17)')+b+act28('3D map','nav28(0)')+'<p class=ref28>Parallax · Aaron South<br>'+['FIGURES.md',...files,'products.csv','README.md'].map(k=>'<a rel="noopener" target="_blank" href="'+root+k+'">'+k+' ↗</a>').join(' · ')+'</p>');queue()
}
function draw32(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip){
 const d=data32(),a=cyan28,b=gold28,pink='#ff9287',z=Math.min(w*.91,h*.8)*zoom,l=X-z/2,y=Y-z/2;
 function photo(k,x=l,t=y,size=z){
  let id=(k.startsWith('dust')?'photo31':'photo32')+k,r=bit28[id];
  if(!r){r=bit28[id]=new Image();r.onload=queue;r.src=load(id)}
  if(r.naturalWidth)c.drawImage(r,x,t,size,size)
 }
 function bar(x,t,v,len,unit){
  let r=t+v-14;line(x+12,r,x+12+len*v,r,'#060e1c',5);line(x+12,r,x+12+len*v,r,'white',2);
  label(x+12,r-6,unit,'white',11);label(x+v-12,r,'E ←   N ↑','white',10,'right')
 }
 const title=t=>label(w/2,top+16,t,'#deedf7',m?11:14,'center'),foot=(t,color=a)=>chip(w/2,bottom-12,t,color);
 if(view29===13){
  let ex=delay32(),u=ex.a,v=waveView32;
  let keys=[u.start,u.end].map(k=>(k>48?'dust':'wave')+k);
  if(v===3){
   title('CAS A   /   LOCAL PLANE TRIAL    ·    PC')
   let s=L/(Math.max(68,Math.abs(ex.z)*1.15,ex.r)*2.5),A=u.ang,co=cos(A),si=sin(A);
   let P=(i,j)=>proj([-(ex.r+i)*si+j*co,-(ex.r+i)*co-j*si,ex.z+ex.g*i+ex.f*j],s);
   let q=P(0,0),r=proj([0,0,0],s),scale=23/Math.max(1,Math.hypot(ex.g,ex.f));
   for(let i=-5;i<=5;i++){
    let f=i/5*scale;
    line(...P(f,-scale).slice(0,2),...P(f,scale).slice(0,2),'#89e4dc87');
    line(...P(-scale,f).slice(0,2),...P(scale,f).slice(0,2),'#89e4dc87')
   }
   let t=proj([0,0,51],s),g=t;
   line(X,Y,t[0],t[1],'#acc8f1',1,[3,4]);line(X,Y,q[0],q[1],b,2);
   line(q[0],q[1],q[0]+g[0]-X,q[1]+g[1]-Y,a,2);
   halo(X,Y,b);halo(q[0],q[1],a);label(X+9,Y+20,'Cas A',b);
   label(q[0]+(q[0]>X?10:-10),q[1]+(q[1]>Y?17:-14),u.name,a,13,q[0]>X?'left':'right');label(t[0]+4,t[1]-6,'to Earth','#d2e4f4',12);
   foot('Drag to orbit  ·  '+ex.angle.toFixed(1)+'° conditional tilt',b);return
  }
  title(u.name.toUpperCase()+'    /    WEBB F444W     ·     '+u.utc.slice(0,4))
  if(!v){
   let t=Math.min((w-45)*.5,h*.76)*zoom;if(m)t=Math.min(h*.395,w*.89)*zoom;
   keys.forEach((k,i)=>{
    let x=X-t/2+(m?0:(i-.5)*(t+10)),r=Y-t/2+(m?(i-.5)*(t+10):0);
    photo(k,x,r,t);label(x+12,r+23,[u.utc,u.utc2][i].slice(0,10),i?a:b,13);bar(x,r,t,10/56,'10″')
   })
   foot('2D fit  '+u.rad.toFixed(3)+'″ out   /   '+u.perp.toFixed(3)+'″ across');return
  }
  if(v===5){
   let k=flip32; c.save();c.beginPath();c.rect(l,y,z,z);c.clip();photo(keys[k],X-z*1.5,Y-z*1.5,z*3);c.restore();
   bar(l,y,z,9/56,'3″');foot([u.utc,u.utc2][k].slice(0,10)+'   /   3×  ·  sky grid');return
  }
  photo(keys[v===2?1:0]);bar(l,y,z,10/56,'10″');
  if(v===4){
   let r=z*.40;dot(X,Y,r,'#06111ad9');dot(X,Y,r,'#79aec2',false)
   for(let k of [.2,.4])dot(X,Y,r*k/.48,'#91a3c95e',false)
   line(X-r,Y,X+r,Y,'#ffffff46');line(X,Y-r,X,Y+r,'#ffffff46');
   function arrow(v,col){let x=X+v[1]*r/.48,t=Y+v[0]*r/.48;line(X,Y,x,t,col,2.4);halo(x,t,col,4)}
   arrow([cos(u.ang)*u.expected,sin(u.ang)*u.expected],b);arrow(u.shift,a);
   label(X,Y-r+20,'N   ·   rings 0.20″',a,11,'center')
   foot('Gold  radial rule    /    Cyan  measured')
  }else foot((v===2?u.utc2:u.utc).slice(0,10)+'    ·    56″ field')
 }else if(view29===14){
  let rows=d.depth.rows,colors=[pink,b,'#8dc4ff',a],m1=band32===5;
  if(band32===4){
   title('LOOKBACK TIME   /   BILLION YEARS');
   let pos=t=>w*.115+t/11*w*.80;
   for(let t=0;t<11;t+=2){line(pos(t),Y-h*.28,pos(t),Y+h*.26,'#bdd4ff46');label(pos(t),Y+h*.31,''+t,'white',12,'center')}
   rows.forEach((q,i)=>{
    let z=depth32(i)[0],ty=Y+(i-1.5)*h*.13,col=colors[i];
    label(w*.06,ty+4,q.tag,col,15);line(pos(0),ty,pos(z[1]),ty,col+'68',1.5);
    line(pos(z[0]),ty,pos(z[2]),ty,col,4);halo(pos(z[1]),ty,col,i===knot32?7:4);
    label(pos(z[1]),ty-15,z[1].toFixed(2),col,13,'center')
   });foot('3D-HST    ·    95% fit ranges');return
  }
  title(['WEBB   /   4.44  ·  2.00  ·  0.90 µm','WEBB   /   3.60  ·  2.10  ·  1.40 µm','ROMAN   /   F146','HUBBLE   /   F140W','','TRIAL LENS    /    '+sigma32+' km/s'][band32])
  photo(['long','medium','wfi','F140W','','long'][band32]);bar(l,y,z,1/10.48,'1″');
  rows.forEach((q,i)=>{
   let x=X+q.x*z/10.48,t=Y+q.y*z/10.48,col=colors[i],r=(i===knot32?.47:.32)*z/10.48;
   if(m1&&i===lens32){let p=depth32(knot32===2?2:0)[lens32===1?3:4];dot(x,t,z/10.48*p[0]*(sigma32/p[2])**2,'white',false)}
   dot(x,t,r,col,false);label(x,t+(i===0||i===3?r+18:-r-7),q.tag,col,15,'center')
  });
  foot(m1?'White circle  ·  predicted critical radius':rows[knot32].tag+'   /   z ≈ '+rows[knot32].z_best.toFixed(3)+'    ·    '+depth32()[0][1].toFixed(2)+' Gyr ago')
 }else if(view29===15){
  let u=d.flow,i=spinView32;
  if(i===3){
   title('CO(1–0)    /    1.5″ BEAM    ·    KELVIN')
   let px=v=>X+v*z/350,py=t=>Y+z*(.22-t*.105),s;
   for(let k of [0,2,4]){line(px(-150),py(k),px(150),py(k),'#9faab679');label(px(-150)-18,py(k),''+k)}
   for(let k=-150;k<=150;k+=50)label(px(k),py(-1),''+k,'#d7e0eb',11,'center');
   for(let [v,k] of [[u.marker.pred,b],[u.marker.v,a]])line(px(v),py(-.5),px(v),py(5),k,2,[6,4]);
   u.marker.line.forEach((k,i)=>{let t=-297.5+5*i;if(Math.abs(t)<152){let r=[px(t),py(k)];if(s)line(...s,...r,'#fff',1.5);s=r}})
   foot('−80.8 measured    /    −59.9 model  km/s');return
  }
  title(['PAWS    /    MEASURED CENTROIDS','DISK    /    FITTED VELOCITIES','RESIDUAL    /    MEASURED − MODEL'][i]);
  let scale=z/54;
  for(let [e,n,v,p]of u.m){
   let q=[v,p,v-p][i],k=Math.min(1,Math.abs(q)/(i===2?34:85));
   c.globalAlpha=.24+k*.76;dot(X-e*scale,Y-n*scale,scale*.81,q>0?pink:'#67ceff');c.globalAlpha=1
  }
  let t=173*Math.PI/180,x=X-1.409*scale,r=Y-.929*scale;
  line(x+sin(t)*z*.41,r+cos(t)*z*.41,x-sin(t)*z*.41,r-cos(t)*z*.41,'white',1,[6,5]);
  dot(X+4.8*scale,Y-22.8*scale,9,b,false);bar(l,y,z,10/54,'10″');
  foot(i===2?'Blue below   /   red above   ·   ±34 km/s':'Blue toward   /   red away   ·   ±85 km/s')
 }else{
  let t=rim32;
  title(['M33    /    21  ·  10  ·  7.7 µm','M33    /    7.7 µm','M33    /    10 µm','M33    /    21 µm','ROMAN F129    /    29 DEC 2026'][t]);
  photo(['tri','rim770w','rim1000w','rim2100w','south'][t]);let n=[60.08,32.08,32.08,32.08,84.88][t];bar(l,y,z,5/n,'5″')
  if(t===4){
   let [x,v]=d.south.worst;dot(X+x*.08*z/n,Y+v*.08*z/n,9,b,false);foot('Gold   /   aperture outlier · PSF check fails',b)
  }else{
   let x=X-(t?0:.64*z/n),r=Y+(t?0:4.08*z/n);
   dot(x,r,z*9/n,'#ffc983ad',false);dot(x,r,5,a,false)
   if(t)for(let j=0;j<12;j++){
    let u=Math.PI*(j+.5)/6;dot(x-sin(u)*z*9/n,r-cos(u)*z*9/n,3.6,d.shell.scores[t-1].values[j]>0?a:pink)
   }
   foot(t?'Cyan above   /   coral below local mean':'9″ trial rim    ·    60″ field')
  }
 }
}
