// Linked to the v28 map camera, time controls, orbit branches and immutable observations.
let wipe29=50,cache29,view29=17,near29='NW',tracer29=2,kind29='NFW',star29=1,key29='andromeda_06',field29=0,layer29=2,phase29=1,pick29=-1,reverse29=0;
function data29(){return cache29??=load('evidence29')}
function mode29(k){if(k===9)wavePair32=0;view29=k;pick29=-1;nav28(3)}
function toggle29(k){field29=k;wipe29=50;layer29=2;mode29(4)}
function menus29(){if(view29>=17)return ['Paths','Dragon','Rim','Pulse','v32'].map((s,i)=>act28(s,'mode29('+(i===4?13:17+i)+')',view29===i+17)).join('');if(view29>=13)return ['Waves','Layers','Spin CO','Fields','v31'].map((l,k)=>act28(l,'mode29('+(k===4?9:13+k)+')',view29===k+13)).join('');if(view29>=9)return ['Echo','M51','Returns','Deep','Earlier'].map((l,k)=>act28(l,'mode29('+(k===4?6:9+k)+')',view29===k+9)).join('');return ['Flow','Spin','Mass','Orbit','Images','Pulse','Gas','Lens'].map((t,k)=>act28(t,'mode29('+k+')',view29===k)).join('')+act28('New','mode29(9)')}
function rule29(){return ['Which way does M31 turn?','The hidden tilt','What pulls the satellites?','Bound or close?',['Whirlpool','NGC 604','M33 off field','J0100+2802'][field29],'A clock in F129','Does the lane trace gas?','Four paths through J1331','Same sky, different light','How far behind Cas A?','What lights the lane?','A return in two bands','A deeper sky','Which way does light move?','One arc, how many depths?','What moves the gas?','Is that a closed shell?','Four paths, one quasar','A flicker in the Dragon?','One rim, several sources','Predict the next visit'][view29]}
function pole29(){
 let {disk:d,gravity:g}=data29(),h=orbits28()[which28],a=r=>r.near===near29&&r.halo===halo28&&r.sample===h.sample,b=r=>r.D===far28&&r.n===star29&&r.kind===kind29;
 let p=d.poles.find(r=>a(r)&&r.D===far28),spread=d.spread.find(a),cur=g.curves.filter(b),sats=g.sats.filter(b),sat=sats.find(r=>r.key===key29);
 return {p,spread,h,cur,sat,sats,fit:g.models.find(b),d}
}
function refs29(k){
 let base='https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v29-data/research-data/v29/';
 let a=['tracers.csv','poles.csv','forces.csv','../v28/gravity.csv','products.csv','phase.csv'][k],b=['disk','disk','mass','disk','image','clock'][k];
 return '<p class=ref28>Aaron South · Parallax v29<br>'+[[a,'Rows'],[b+'29.py','Replay'],['FIGURES.md','Figures & credits'],['README.md','Sources']].map(([l,x])=>'<a target="_blank" rel="noopener" href="'+base+l+'">'+x+' ↗</a>').join(' · ')+'</p>'
}
function coords29(e,n){
 let x=e/785,y=n/785,b=41.26875*Math.PI/180,r=cos(b)-y*sin(b),D=180/Math.PI;
 return (10.68471+D*Math.atan2(x,r)).toFixed(6)+'°, +'+(D*Math.atan2(sin(b)+y*cos(b),Math.hypot(x,r))).toFixed(6)+'°'
}
function panel29(){
 if(view29>=17)return panel33();
 if(view29>=13)return panel32();
 if(view29>=9)return panel31();
 if(view29>=6)return panel30();
 let {p,spread,h,cur,sat,sats,fit,d}=pole29(),{clock:j,picture:q,alias:a}=data29(),k=view29;
 let s=(x,y)=>'<div class=note28><b>'+x+'</b>'+y+'</div>',f=(x,n=1)=>x.toFixed(n),u=near29==='NW',
 face=list28([['NW','NW near'],['SE','SE near']],near29,'near29'),D=list28([[761,'761 kpc'],[784,'784 kpc']],far28,'far28'),
 pm=list28([[0,'Full'],[1,'Supergiants']],which28,'which28')+list28([[0,'Disk frame'],[1,'Halo frame']],halo28,'halo28'),
 v=d.points[pick29],read='',body='',L=(i,n)=>act28(n,'mode29('+i+')',true)
 if(k===0){
  read='M31   /   received light<br><strong>NE recedes · SW approaches</strong><br>Relative to −301 km/s heliocentric';
  body=list28([[2,'Both'],[0,'H II'],[1,'PN']],tracer29,'tracer29')+
  (v?s(v[0]+' · selected',coords29(v[1],v[2])+'<br>'+f(v[3]-301)+' km/s heliocentric<br>'+f(v[1])+' east, '+f(v[2])+' north kpc<br>H I model residual '+f(v[3]-(reverse29?-1:1)*v[6])+' km/s'):s('Tap a measured velocity','Large marks are H II regions. Small marks are planetary nebulae. Colors show motion relative to the center.'))+
  s('Test the sign of the H I field','Median absolute residuals, km/s')+list28([[0,'NE recedes'],[1,'Reverse']],reverse29,'reverse29')+
  s(d.rows.filter((r,i)=>i%3===0).map(r=>r.tracer+' '+f(reverse29?r.reverse:r.MAE)).join('   /   '),'93 of 94 H II and 714 of 747 PN agree with NE receding. Cuts use 8.5–25 kpc on the 785 kpc H I scale. The map includes 5–30 kpc.')+
  s('Different tracers, one disk','Circular speed proxies 251 vs 222 km/s. Even in 90 matched pairs, H II runs 23 km/s higher (bootstrap 11–31). Dispersion, selection and depth could contribute. Excluding pairs within 30 pc still gives 28 km/s.')+L(1,'Resolve the tilt →')+s('Spectra','Merrett et al. • Sanders et al. • Corbelli et al. • ICRS 10.68471°, +41.26875°. Arm winding is unmeasured.')
 }else if(k===1){
  read='Inferred disk spin<br><strong>'+(u?'Counterclockwise':'Clockwise')+'</strong><br>As seen north up, east left';
  body=act28('Compare J1331 →','mode29(7)')+face+s('East, north, away','Unit pole (+0.774, −0.598, '+(u?'−':'+')+'0.210). Velocities allow either tilt. PHAT resolved-star reddening favors NW near. The plate test is inconclusive.')+
  s('Disk × orbital pole',f(p.angle)+'° at t = 0. '+(far28===761?'30,000 draws give '+f(spread.median)+'° ('+f(spread.lo)+'–'+f(spread.hi)+'°).':'Distance stress test.')+' The inset compares Galactic poles. Close poles need not imply a physical link.')+pm+D+
  s('Perspective correction','Project this bulk motion onto each sightline. The H II proxy becomes '+f(d.bulk.find(r=>r.D===far28&&r.sample===h.sample&&r.tracer==='HII').speed)+' km/s vs 251.5 uncorrected.')+s('Internal and bulk motion','Systemic transverse speed '+f(h.speed)+' km/s. At '+mass28+' trillion solar masses the first minimum is '+f(h.peri)+' kpc. Flipping the tilt leaves the point-mass orbit fixed.')+L(3,'Follow this orbit →')+L(2,'Infer the force →')+s('Emission state','Light took about '+f(far28*.00326156,2)+' Myr. Disk tilt 77.9°, PA 37.7°. Rigid reference plane with no warp.')
 }else if(k===2){
  let m=cur[12],v=data29().gravity.sats.find(r=>r.key===key29&&r.D===far28&&r.n===star29&&r.kind!==kind29);
  read='At '+sat.name+' · model<br><strong>'+f(sat.a)+' km/s/Gyr</strong><br>Distance draws '+f(sat.a16)+'–'+f(sat.a84)+' · 16–84%';
  body=list28([['NFW','NFW'],['core','Cored']],kind29,'kind29')+s('Stellar mass multiplier','Fixed gas · refit halo at each setting')+list28([[.7,'0.7×'],[1,'1.0×'],[1.3,'1.3×']],star29,'star29')+D+
  s('Outer H I test','Held-out RMS '+f(fit.held)+' km/s vs '+f(fit.stars)+' from baryons alone. Refit through 30.5 reference kpc. Halo contributes '+f(100*m.fraction,0)+'% of inward field at '+f(m.r)+' kpc.'+(fit.rscale<1.01?' Core scale hits 1 kpc lower bound.':''))+
  '<select id=sat29 aria-label="Neighbor" onchange="key29=this.value;refresh28()">'+sats.map(r=>'<option value="'+r.key+'" '+(sat===r?'selected':'')+'>'+r.name+'</option>').join('')+'</select>'+
  s('Predicted instantaneous field','At '+f(sat.r)+' kpc the other profile gives '+f(v.a)+' km/s/Gyr. '+(sat.r>30.5*far28/785?'Extrapolated beyond the fit. ':'Inner spherical approximation. ')+'The arrow points to M31. No tidal history or measured acceleration follows.')+
  s('Across a 1 kpc test pair','Radial stretch '+f(sat.stretch,2)+' and sideways compression '+f(sat.compress,2)+' km/s/Gyr. No satellite size or binding assumed.')+s('What could decide?','Outer tracers with independent distances and velocities. The two profiles fit similar speeds here yet disagree far away. The encounter keeps its separate total mass.')+L(3,'Compare orbital models →')+act28('Satellite velocities ↗','openField(80)')
 }else if(k===4){
  let g=q.groups[[0,2,5,4][field29]],D=field29===0?8.4:field29===1?.809:null;
  read='ICRS · '+f(g.ra,6)+'°, '+f(g.dec,6)+'°<br><strong>'+rule29()+'</strong><br>'+(D?'10″ ≈ '+f(D*48.481)+' pc at '+D+' Mpc':'No physical scale assumed')
  body=act28('Test CO →','mode29(6)')+act28('Other fields →','mode29(8)')+'<div class=opts28>'+['M51','NGC 604','M33 off','Quasar'].map((v,i)=>act28(v,'toggle29('+i+')',i===field29)).join('')+'</div>'+
  (field29<2?list28([[0,field29?'Near IR':'Roman'],[1,field29?'Mid IR':'Webb'],[2,'Split']],layer29,'layer29'):'')+
  (field29<2&&layer29===2?'<label>Scan across the field<input aria-label="Reveal bands" type=range min=0 max=100 value="'+wipe29+'" oninput="wipe29=+this.value;queue()"></label>':'')+
  s('Received light · RGB in µm','56″ square. North up, east left. Independent stretches. Black includes gaps and masks. Ring marks '+(field29?'the field center.':'a lane at 202.467038°, +47.201333°.'))+
  [s('16 Dec 2026 × June 2023','Roman F158/F062 color follows Webb F770W after radial subtraction. Rank correlation +0.426 across 1,159 grid points. Rotate the IR map by 90°, 180°, 270° and get −0.105, +0.153, −0.053. Dust is plausible. Populations and registration matter.')+act28('Earlier companion ↗','openField(94)'),
   s('26–28 Jan 2024','The infrared rim surrounds an open cavity in projection. At the inherited M33 distance, this frame spans about 220 pc, a tenth of the M51 field width in parsecs. No shell depth measured.'),
   s('18 Dec 2026','GO 9622 off field. The gradient across 21 µm and compact sources have different morphologies. No M33 membership assumed.'),
   s('4–18 Dec 2025','GO 6827 released 19 Dec 2026. Diffraction and broad stripes complicate interpretation of faint companions.')][field29]+
  s('MAST · NASA Roman, NASA/ESA/CSA Webb, STScI',Object.entries(q.refs).filter(([i])=>i[0]==='mnbq'[field29]).map(([i,v])=>'<a target="_blank" rel="noopener" href="'+v.url+'">'+v.id+'</a>').join('<br>'))
 }else if(k===5){
  read='Candidate · Roman WFI01<br><strong>'+f(j.P,2)+' minutes</strong><br>Day-to-day correlation '+f(j.r,3);
  body=s('20 Dec · archive check','190 F129 exposures match the prior IDs exactly through Dec 19 17:47:30.808 UTC. Still awaiting a new detector placement.')+list28([[0,'UTC'],[1,'Phase'],[2,'Double period']],phase29,'phase29')+s('The earlier dip repeats','74 exposure starts on Dec 18 set the sinusoid. It predicts 116 on Dec 19 after daily centering. None of 319 other stars matches this closely. Exploratory selection.')+
  s('Clock or orbit?','Two apertures give 102.67 and 102.69 min. A 205.37 min binary with two minima could mimic the signal. Blends or detector effects remain possible.')+
  s('Forecast · 20 Dec 2026','Low samples near 00:55 and 02:37 UTC on the exposure-start clock. Use an offset detector and test alternating depths for several cycles. Same-pixel F129 visits so far.')+
  s('GO 1098 · 1.29 µm','ICRS 136.35380362°, −70.06509319°. Distance unknown. Earlier WFI05 and WFI08 phase tests are mixed. NASA Roman / STScI.')+act28('Earlier controls ↗','openField(104)')
 }
 html('detail','<div id=read28>'+read+'</div>'+body+refs29(k));queue()
}
function draw29(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip){
 if(view29>=17)return draw33(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip);
 if(view29>=13)return draw32(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip);
 if(view29>=9)return draw31(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip);
 if(view29>=6)return draw30(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip);
 let {p,cur,sat,sats,d}=pole29(),{clock:j}=data29(),k=view29,R=L*.43,u=near29==='NW'?1:-1;
 const red='#ff9974',blue='#6bbafa',a=cyan28,b=gold28,ice='#bbcee3',fs=m?11:14;
 const text=(x,y,t,col=ice)=>label(x,y,t,col,fs,'center');
 function arrow(x,y,u,v,col){
  line(x,y,u,v,col,2);let t=Math.atan2(v-y,u-x);
  for(let z of [-.45,.45])line(u,v,u-10*cos(t+z),v-10*sin(t+z),col,2)
 }
 function path(fn,col,th=1,N=120){
  let [x,y]=fn(0);for(let i=1;i<=N;i++){let [r,t]=fn(i/N);line(x,y,r,t,col,th);x=r;y=t}
 }
 if(k===0||k===1){
  let t=37.7*Math.PI/180,i=77.9*Math.PI/180,S=sin(t),C=cos(t),g=cos(i),l=sin(i),scale=R/27;
  let rot=(e,n,z=0)=>k===0?[X-e*scale,Y-n*scale]:proj([-e,z,n],scale);
  let xy=(x,y)=>rot(x*S-y*C*g,x*C+y*S*g,-u*y*l);
  let loop=(r,v)=>xy(r*cos(v),r*sin(v))
  for(let r=2;r<=30;r+=2)path(z=>loop(r,z*2*Math.PI),r%10?'#86b7d12a':'#86b7d17a')
  for(let r=0;r<12;r++){let [x,y]=loop(30,Math.PI*r/6);line(X,Y,x,y,'#a5d0e13b')}
  d.points.forEach(([name,e,n,v,r,t,y],id)=>{
   let HII=name[0]==='H';if(tracer29!==2&&HII!==(tracer29===0))return;
   let [x,y0]=rot(e,n,-u*(-e*C+n*S)*l/g),col=v>0?red:blue;
   if(k===0&&reverse29&&Math.sign(v)!==Math.sign(-y))col='#70869c'
   dot(x,y0,(HII?2.5:1.35)*(m?.8:1),col+(HII?'fa':'c2'));
   if(k===0)places.push([x,y0,200000+id,6])
  });
  halo(X,Y,'#ffffff',4)
  if(k===0){
   for(let sign of [-1,1]){
    let [x,y]=xy(20*sign,0),dx=sign*(m?51:94),dy=sign*18,cl=sign===1?red:blue;
    line(x,y,x+dx,y-dy,cl);text(x+dx,y-dy-9,sign===1?'NE  +196':'SW  −218',cl)
   }
   text(w/2,top+18,'H II    /    median relative velocity in km/s',ice)
   let y0=bottom-52;
   text(w*.28,y0,'●  Approaching',blue);text(w*.72,y0,'●  Receding',red)
   chip(w/2,bottom-17,reverse29?'Reversed H I  ·  gray disagrees':'N ↑   E ←    /    tap a tracer   ·   bold rings 10 kpc',a)
   if(pick29>=0){let [n,e,t,v]=d.points[pick29], [x,y]=rot(e,t);dot(x,y,8,'#fff',false);chip(w/2,top+49,n+'   '+(v-301).toFixed(1)+' km/s heliocentric',a)}
  }else{
   for(let z of [0,Math.PI]){
    path(r=>loop(23,z+u*(.87-r*1.4)),b,2,24)
    let [x,y]=loop(23,z-u*.42),[A,B]=loop(23,z-u*.53);arrow(x,y,A,B,b)
   }
   let [x,y]=rot(C*l*23,-S*l*23,-u*g*23);arrow(X,Y,x,y,a);text(x,y-10,'Spin',a)
   let [nx,ny]=xy(0,25*u);text(nx,ny+17,'Near',b)
   text(w/2,top+18,'Inferred plane   /   drag to turn   /   '+near29+' near',ice)
   chip(w/2,bottom-19,p.angle.toFixed(1)+'° to orbital pole  ·  '+p.sample,a);
   let A=w*.18,B=bottom-83;dot(A,B,34,'#82bfd455',false)
   for(let [vec,col] of [[[p.x,p.y,p.z],lilac28],[[p.lx,p.ly,p.lz],a]]){
    let [x,y]=proj(vec,34);arrow(A,B,A+x-X,B+y-Y,col)
   }
   text(w*.41,B-2,'Orbit',lilac28);text(w*.41,B+16,'Spin',a)
  }
 }else if(k===2){
  let left=w*.115,right=w*.93,y=top+h*.43,px=r=>left+(r-7)/31*(right-left),py=v=>y-(v-60)*h*.3/230;
  c.fillStyle='#7adfcc10';c.fillRect(px(22*far28/785),py(290),px(31*far28/785)-px(22*far28/785),py(60)-py(290))
  for(let v of [100,150,200,250]){line(left,py(v),right,py(v),'#a9c9ee45');text(left-19,py(v)+4,v)}
  for(let r of [10,20,30])text(px(r),y+9,r+' kpc')
  text(w/2,top+14,'H I   /   km/s   ·   shaded test radii',ice)
  for(let [key,col] of [['normal',b],['train',a]]){
   cur.forEach((r,i)=>{if(i>0){let t=cur[i-1];line(px(t.r),py(t[key]),px(r.r),py(r[key]),col,2)}});
  }
  for(let t of cur){let x=px(t.r);line(x,py(t.v-t.err),x,py(t.v+t.err),'#fff8');dot(x,py(t.v),2.5,'#fff')}
  text(w*.26,top+h*.087,'Baryons',b);text(w*.69,top+h*.087,'+ halo  /  inner fit',a)
  let mid=top+h*.71,sc=Math.min(R*.95,h*.185)/Math.max(120,sat.r)
  for(let r of sats){
   let [x,v]=proj([-r.x,r.z,r.y],sc);if(Math.abs(v-Y)>h*.20)continue;dot(x,v+mid-Y,2.7,'#acbfee99')
  }
  let [A,B]=proj([-sat.x,sat.z,sat.y],sc);B+=mid-Y
  halo(X,mid,b,4);halo(A,B,a,4);arrow(A,B,X,mid,a);
  text(X,mid-15,'M31',b);text(clamp(A,76,w-76),Math.min(bottom-39,B+20),sat.name,a)
  chip(w/2,bottom-17,sat.r.toFixed(1)+' kpc   ·   '+sat.a.toFixed(1)+' km/s/Gyr   ·   drag',a)
 }else if(k===4){
  let pair=[['mR','mW'],['nW','nI'],['bW'],['qW']][field29];
  function paint(i,x,y,size){
   let id='photo29'+pair[i],r=bit28[id];if(!r){r=bit28[id]=new Image();r.onload=queue;r.src=load(id)}
   if(r.naturalWidth)c.drawImage(r,x-size/2,y-size/2,size,size)
  }
  let both=pair.length>1&&layer29===2;
  if(both&&wipe29===50&&w>h*1.19){let z=Math.min(w*.475,h*.81)*zoom;paint(0,X-z*.51,Y,z);paint(1,X+z*.51,Y,z)}
  else if(both&&wipe29===50&&h>w*1.28){let z=Math.min(w*.89,h*.425)*zoom;paint(0,X,Y-z*.51,z);paint(1,X,Y+z*.51,z)}
  else if(both){let z=L*.89,U=X+z*(wipe29*.01-.5);paint(0,X,Y,z);c.save();c.beginPath();c.rect(U,0,w,H);c.clip();paint(1,X,Y,z);c.restore();line(U,Y-z/2,U,Y+z/2,a)}
  else paint(pair.length===1?0:layer29,X,Y,L*.85)
  text(w/2,top+16,['M51   /   Roman 2026 × Webb 2023','NGC 604   /   GO 6555 · Jan 2024','M33 OFF   /   GO 9622 · 18 Dec 2026','GO 6827   /   Dec 2025 · released 2026'][field29])
  chip(w/2,bottom-15,['Ring   ·   202.467038°  +47.201333°','10″   ·   39.2 pc if at M33','Background pointing   ·   56″','Center   ·   15.054233°  +28.040500°'][field29],a)
 }else{
  let [A,B]=j.coeff,per=j.P*(phase29===2?2:1),mod=t=>t/per-Math.floor(t/per),fn=t=>A*cos(2*Math.PI*t/j.P)+B*sin(2*Math.PI*t/j.P)
  text(w/2,top+19,'1098   /   relative F129 flux · 18–19 Dec 2026')
  for(let i of [0,1]){
   let T=i?j.u:j.t,F=i?j.y:j.v,avg=f=>f.reduce((s,x)=>s+x,0)/f.length,y0=top+h*(i?.68:.285),base=avg(F),bias=avg(T.map(fn)),lo=T[0],dx=T.at(-1)-lo;
   let px=t=>w*(.13+.79*t),py=f=>y0-f*h*4.2;
   for(let v of [-.02,0,.02]){line(px(0),py(v),px(1),py(v),'#80a4c450');text(w*.07,py(v)+4,Math.round(v*100)+'%')}
   text(w/2,y0-h*.125,i?'19 Dec    /    fixed prediction':'18 Dec    /    sinusoid fit',i?rose28:a)
   path(v=>[px(v),py(fn(phase29?v*per:lo+v*dx)-bias)],b,1.7,300)
   T.forEach((v,n)=>dot(px(phase29?mod(v):(v-lo)/dx),py(F[n]-base),m?2.1:3,i?rose28:a))
   for(let q of [.05,.5,.95])text(px(q),y0+h*.129,phase29?(q*per).toFixed(1)+' m':new Date(Date.UTC(2026,11,18)+(lo+dx*q)*60000).toISOString().slice(11,16))
  }
  chip(w/2,bottom-20,phase29?'Folded at '+per.toFixed(2)+' min   ·   gold model':'UTC starts   /   gaps have no points',b)
 }
}
