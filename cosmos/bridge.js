let beltMode=false,candleMode=false,beltPack,candles,activeSN=112,activePair=112;
function getSN(){return candles??=load('snia')}
function getBelt(){
 if(!beltPack){
  beltPack=load('belt');let {columns,data}=beltPack.orbits;
  beltPack.bodies=data.map(row=>{
   let r=Object.fromEntries(columns.map((k,i)=>[k,row[i]])),N=r.om*rad,w=r.w*rad,I=r.i*rad;
   r.name=r.full_name;r.id=r.spkid;
   r.U=[cos(N)*cos(w)-sin(N)*sin(w)*cos(I),sin(N)*cos(w)+cos(N)*sin(w)*cos(I),sin(w)*sin(I)];
   r.V=[-cos(N)*sin(w)-sin(N)*cos(w)*cos(I),-sin(N)*sin(w)+cos(N)*cos(w)*cos(I),cos(w)*sin(I)];
   r.minorB=r.a*Math.sqrt(1-r.e*r.e);return r
  });delete beltPack.orbits
 }
 return beltPack
}
function orbitalXYZ(r,E){
 let X=r.a*(cos(E)-r.e),Y=r.minorB*sin(E);
 return [X*r.U[0]+Y*r.V[0],X*r.U[1]+Y*r.V[1],X*r.U[2]+Y*r.V[2]]
}
function minorPositions(){
 let JD=Date.parse(day+'T00:00:00Z')/86400000+2440587.5;
 for(let r of getBelt().bodies){
  let M=(r.ma*rad+(JD-r.epoch)*2*pi/r.per)%(2*pi);
  if(M>pi)M-=2*pi;if(M< -pi)M+=2*pi;
  let E=r.e>.8?(M<0?-pi:pi):M;
  for(let j=0;j<16;j++){let de=(E-r.e*sin(E)-M)/(1-r.e*cos(E));E-=de;if(Math.abs(de)<1e-11)break}
  r.p=orbitalXYZ(r,E);r.d=Math.hypot(...r.p);points.push(r)
 }
}
function frameMinor(){
 let r=points[chosen];linear=true;txt('linear','Linear AU');zoom=clamp(29/r.ad,.014,9);pan=[0,0];tilt=1.06;queue();$('right').classList.remove('open')
}
function seeRock(n){go(0);scale(0,true);let j=points.findIndex(r=>r.spkid===n);if(j>=9){choose(j);frameMinor()}}
function paintBelt(text,pick){
 let notable=[20000001,20000004,20134340,20136199,20090377,20136108,20136472];
 if(chosen>=9)path(Array.from({length:241},(_,i)=>project(orbitalXYZ(pick,2*pi*i/240))),'#79efd1ce',1.5);
 for(let i=9;i<points.length;i++){
  let r=points[i],[x,y]=project(r.p);if(x<0||x>W||y<0||y>H)continue;
  let big=notable.includes(r.spkid),color=r.outer?'#a5bbff':r.a>4.7?'#efb77c':'#91dce5',s=big?3.25:r.outer?2.1:1.15;
  if(big||i===chosen){dot(x,y,8,color+'2d');dot(x,y,3.2,color)}
  else{ctx.fillStyle=color+(r.outer?'c8':'c0');ctx.fillRect(x-s/2,y-s/2,s,s)}
  places.push([x,y,i,4]);
  if(labels&&big&&i!==chosen)text(x,y-10,r.name.split(' ')[1],color)
 }
 if(chosen>=9){let [x,y]=project(pick.p);dot(x,y,4,'#b5ffec');ring(x,y,10,'#85efde');text(x,y-16,pick.name,'#99fff3',true)}
}
function gapLab(){
 const d=getBelt();
 tab('<div class=row><select id=cutA aria-label="Diameter threshold">'+[10,20,50].map(n=>opt(n,'Over '+n+' km')).join('')+'</select><select id=gapA aria-label="Jupiter resonance">'+['3:1','5:2','7:3','2:1'].map(n=>opt(n,n+' with Jupiter')).join('')+'</select><select id=widthA aria-label="Half width">'+[.015,.01,.02].map(n=>opt(n,'± '+n+' AU')).join('')+'</select></div><canvas id=histA width=1050 height=620></canvas><p>Each bar spans 0.01 AU in semimajor axis. Select a gap to see how many bodies orbit near the corresponding period ratio. The gold band is compared with two teal bands of equal width.</p><div class=row><button onclick="go(0);scale(0,true)">Explore 3D orbits →</button><button onclick="seeRock(20134340)">Pluto</button><button onclick="seeRock(20090377)">Sedna</button><button onclick="seeRock(20136199)">Eris</button></div>','');
 function redraw(){
  let c=+$('cutA').value,h=+$('widthA').value,all=d.tests.filter(a=>a.cut===c&&a.half===h),r=all.find(a=>a.ratio===$('gapA').value),bins=Array(120).fill(0);
  for(let [u,v] of d.controls){let j=Math.floor((u-2.15)*100);if(v>c&&j>=0&&j<120)bins[j]++}
  let top=Math.ceil(Math.max(...bins)*1.22/8)*8,{x,y,g}=plotFrame('histA',2.15,3.35,0,top,'Catalog count','Semimajor axis  /  AU');
  let a=r.center;
  for(let i=-1;i<=1;i++){g.fillStyle=i?'#77ebd629':'#fbc57d38';g.fillRect(x(a+(2*i-1)*h),53,x(a+2*h)-x(a),490)}
  bins.forEach((v,j)=>{let f=2.15+j*.01;g.fillStyle=Math.abs(f+.005-a)<h?'#ffbe79':'#84c7dc';g.fillRect(x(f),y(v),6.6,y(0)-y(v))});
  for(let t of all){let u=x(t.center);g.setLineDash([6,6]);g.strokeStyle='#e6caaa';g.beginPath();g.moveTo(u,94);g.lineTo(u,y(0));g.stroke();g.setLineDash([]);g.font='bold 24px system-ui';g.textAlign='center';g.fillStyle=t===r?'#ffc86e':'#daeaff';g.fillText(t.ratio,u,79)}
  $('histA').onpointerdown=e=>{let rect=e.currentTarget.getBoundingClientRect(),u=(e.clientX-rect.left)*1050/rect.width;$('gapA').value=all.sort((l,r)=>Math.abs(x(l.center)-u)-Math.abs(x(r.center)-u))[0].ratio;redraw()};
  html('rhs','<div class=ey>Solar System / Kirkwood gaps</div><h2>'+r.ratio+' resonance</h2>'+stat('Predicted center',fmt(a,4)+' AU')+stat('Inner comparison',r.left)+stat('Center count',r.inside)+stat('Outer comparison',r.right)+stat('Mean of flanks',r.flank_mean)+'<p>The asteroid completes '+r.ratio.split(':')[0]+' orbits for every '+r.ratio.split(':')[1]+' of Jupiter’s. Repeated gravitational perturbations can destabilize orbits near these ratios.</p><p>Gaps occur in orbital sizes. An instantaneous picture of the belt can look full because eccentric orbits cross a range of radii. The 2:1 region also lies at the belt’s edge.</p><p>JPL lists diameters over 10 km for 10,171 objects in this sample. The 3D viewer uses 2,677 over 20 km plus a bright outer sample, with one overlap. Missing diameters and survey selection affect counts.</p><a href="https://ssd.jpl.nasa.gov/diagrams/mb_hist.html" target=_blank rel=noopener>JPL comparison ↗</a>')
 }
 for(let k of ['cutA','gapA','widthA'])$(k).onchange=redraw;redraw()
}
function rangeText(vals,k=2){return fmt(Math.min(...vals),k)+' – '+fmt(Math.max(...vals),k)}
function ringLab(){
 let d=load('echo87'),year=2022,choice=0,overlay=true,wide=false,frames={},years=[1994,1998,2003,2007,2012,2016,2022];
 tab('<div class=row><select aria-label="Observation epoch" id=year87>'+years.map(v=>opt(v,(v===2022?'Webb ':'Hubble ')+v)).join('')+'</select><button id=fit87 class=on>Trace ring</button><button id=full87>Full field</button><button id=next87>Next →</button></div><canvas id=pic87 width=960 height=745 style="border-radius:12px"></canvas><div class=row><label for=rgb87>Trace</label><select id=rgb87>'+['RGB · core','RGB · peak','Red · core','Green · core','Blue · core'].map((a,i)=>opt(i,a)).join('')+'</select></div><p id=info87></p><p>Teal dots show measured positions and the thin gold ellipse is the fit. Color channels in a processed composite can mix wavelengths. Watch how the bright knots change between epochs.</p>','');
 let cv=$('pic87'),g=cv.getContext('2d');
 function show(){
  let h=year!==2022,channel=['rgb','rgb','r','g','b'][choice],method=choice===1?'peak':'core',fits=d.fits.filter(q=>q.year===year),p=fits.find(t=>t.channel===channel&&t.method===method&&t.sigma===2),t=years.indexOf(year);
  let plate=h?frames.h:frames.w;
  $('year87').value=year;$('full87').hidden=h;txt('full87',wide?'Zoom in':'Full field');
  if(plate?.naturalWidth){
   let size=h?540:wide?1077:448,ht=h?420:wide?1050:350,bx=h?0:wide?0:310,by=h?0:wide?0:360;
   cv.height=Math.round(960*ht/size);let k=960/size;
   g.save();g.scale(k,k);g.translate(-bx,-by);g.drawImage(plate,h?t%3*540:bx,h?Math.floor(t/3)*420:by,size,ht,bx,by,size,ht);
   if(overlay){
    g.beginPath();g.ellipse(p.x,p.y,p.a,p.b,p.angle,0,7);g.lineWidth=4/k;g.strokeStyle='#07101eaa';g.stroke();g.lineWidth=2/k;g.strokeStyle='#ffcf77';g.stroke();
    if(!choice)for(let r of d.ridges)if(r.year===year&&r.used){g.beginPath();g.arc(r.x,r.y,2.6/k,0,7);g.fillStyle='#36ecd9';g.fill();g.lineWidth=1/k;g.strokeStyle='#05121d';g.stroke()}
   }
   g.restore()
  }
  txt('info87',h?'Hubble · '+year+'    /    NASA, ESA, R. Kirshner and P. Challis. Each montage panel is measured separately.':'Webb NIRCam · September 2022    /    NASA, ESA, CSA, M. Matsuura, R. Arendt, C. Fransson, J. Larsson and A. Pagan.');
  html('rhs','<div class=ey>Large Magellanic Cloud / 1987A</div><h2>A ring in perspective</h2>'+stat('Usable scans',p.used+' / 144')+stat('Long radius',fmt(p.a,1)+' px')+stat('Short radius',fmt(p.b,1)+' px')+stat('Circular-ring tilt',fmt(p.inclination,2)+'°')+stat('16 tracing choices',rangeText(fits.map(t=>t.inclination),1)+'°')+(h?'<p>These panels have no independent angular scale here. Changes in bright regions can shift the fitted ellipse. A size change in pixels alone cannot give an expansion speed.</p>':stat('Angular radius',fmt(p.a_arcsec,3)+'″')+stat('Implied distance',fmt(p.implied_kpc,2)+' kpc')+stat('Across 16 traces',rangeText(fits.map(t=>t.implied_kpc),1)+' kpc')+stat('Ideal echo delay',fmt(p.first_day,0)+' – '+fmt(p.last_day,0)+' d')+'<p>The published UV model gives a radius of 6.23 × 10¹⁷ cm. Dividing by the angular radius gives a distance if both trace the same gas. The two observations are decades apart. The range tests measurement choices only.</p><p>For a thin circular ring the extra light path ranges from R(1 − sin i) to R(1 + sin i). This early light echo differs from the shock that lit knots years later.</p>')+'<div class=row><button onclick="level(3,&quot;LMC&quot;)">Local Group</button><button onclick="openField(0)">Roman field →</button><button onclick="openField(21)">Supernova hosts</button></div><details><summary>Field connection and sources</summary><p>Roman target 20186 lies '+fmt(d.near.find(q=>q.target===20186).from_SN1987A_deg,3)+'° from the Webb field center. Positions alone cannot establish physical association.</p><a href="https://esahubble.org/images/heic1704b/" target=_blank rel=noopener>Hubble ↗</a> · <a href="https://esawebb.org/images/SN1987a-1/" target=_blank rel=noopener>Webb ↗</a> · <a href="https://doi.org/10.1017/S0252921100009702" target=_blank rel=noopener>UV model ↗</a></details>')
 }
 $('year87').onchange=e=>{year=+e.target.value;show()};$('fit87').onclick=e=>{overlay=!overlay;e.target.classList.toggle('on',overlay);show()};$('full87').onclick=()=>{wide=!wide;show()};$('rgb87').onchange=e=>{choice=+e.target.value;show()};$('next87').onclick=()=>{year=years[(years.indexOf(year)+1)%7];show()};
 for(let name of ['w','h']){let f=frames[name]=new Image();f.onload=()=>{if($('pic87')===cv)show()};f.src=d[name]}show()
}
function candleAt(i){activeSN=i;openField(22)}
function siblingAt(i){activePair=i;openField(21)}
function locateSN(i){
 go(0);scale(5,true);zoom=clamp(2.5/points[i].d,1,80);choose(i,true);if(narrow())$('right').classList.add('open')
}
function snHost(i){let k=getSN().events[i].candidate;go(0);scale(4);let j=points.findIndex(q=>q.name===k);if(j>=0)choose(j,true)}
function siblingLab(){
 const pairs=load('sibs'),ev=getSN().events;
 let p=pairs.find(t=>[t.early,t.late].includes(activePair)),set='pan',labels=true;
 tab('<div class=row><select id=pairS aria-label="Host">'+pairs.map(t=>opt(t.early,t.host)).join('')+'</select><select id=bandS aria-label="Image"><option value=pan>Pan-STARRS</option><option value=dss>DSS2</option></select><button class=on id=markS>Positions</button></div><canvas id=sibPic width=850 height=850 style="max-width:560px;margin:auto;border-radius:12px"></canvas><div id=tagS class=row></div><p>North is up and east is left. The markers are projected from rounded catalog coordinates. The survey images show the host environment and may include artifacts. They do not isolate the explosions.</p>','');
 let cv=$('sibPic'),g=cv.getContext('2d'),token=0;
 function show(){
  let a=ev[p.early],b=ev[p.late],imgs=load('host'+p.early),im=new Image(),seq=++token;
  activePair=p.early;$('pairS').value=p.early;
  im.onload=()=>{
   if(seq!==token)return;
   g.drawImage(im,0,0,850,850);
   if(labels)imgs.positions.forEach(([x,y],i)=>{x=(x+.5)*850/600;y=(y+.5)*850/600;let color=i?'#ffca7f':'#64f7df';
    g.beginPath();g.arc(x,y,23,0,7);g.strokeStyle='#050812';g.lineWidth=6;g.stroke();g.lineWidth=3;g.strokeStyle=color;g.stroke();
    g.font='bold 25px system-ui';g.strokeStyle='#050812';g.lineWidth=6;g.strokeText(i?'B':'A',x+30,y+9);g.fillStyle=color;g.fillText(i?'B':'A',x+30,y+9)
   });
   g.fillStyle='#05111bde';g.fillRect(20,773,164,60);g.fillStyle='#fff';g.fillRect(45,794,20/.264*850/600,3);g.font='20px system-ui';g.fillText('20 arcsec',48,822)
  };
  im.src=imgs[set];
  html('tagS',[a,b].map((v,i)=>'<button style="color:'+(i?'#ffca7f':'#64f7df')+'" onclick="candleAt('+v.event+')">'+(i?'B':'A')+' · '+v.aliases+' →</button>').join(''));
  html('rhs','<div class=ey>Pantheon+ / Supernova siblings</div><h2>'+p.host+'</h2>'+stat('Sky separation',fmt(p.separation_arcsec,1)+'″')+stat('Projected spacing',fmt(p.projected_kpc,2)+' kpc')+stat('Observed peak interval',fmt(p.obs_days,1)+' days')+stat('Host frame estimate',fmt(p.rest_days,1)+' days')+'<p>Two Type Ia explosions in one galaxy give a check on distance estimates. Their host distance should be nearly identical.</p>'+stat('A · brightness distance',fmt(a.dL_mpc,2)+' Mpc')+stat('B · brightness distance',fmt(b.dL_mpc,2)+' Mpc')+stat('B − A modulus',fmt(p.delta_mu,3)+' ± '+fmt(p.sigma_mag,3)+' mag')+stat('Difference / uncertainty',fmt(p.abs_z,2)+' σ')+'<p>The estimates differ by '+fmt(Math.abs(1-p.dL_ratio)*100,1)+'% relative to A. The published statistical and systematic covariance leaves this pair consistent with a common distance.</p><div class=row><button onclick="snHost('+a.event+')">Locate galaxy →</button><button onclick="openField(19)">SN 1987A</button></div><details><summary>Identification and image credits</summary><p>'+p.candidate+'. Three published pairs recovered by matching position and heliocentric redshift. At UGC 7228 the two observations of the second event receive equal weight. Projected distances use Planck18 and the mean angular diameter distance.</p><p>CDS HiPS2FITS · Pan-STARRS1 DR1 and Digitized Sky Survey 2. <a href="https://arxiv.org/abs/2112.03863" target=_blank rel=noopener>Scolnic et al. Table 3 ↗</a></p></details>')
 }
 $('bandS').onchange=e=>{set=e.target.value;show()};$('markS').onclick=e=>{labels=!labels;e.target.classList.toggle('on',labels);show()};$('pairS').onchange=e=>{p=pairs.find(t=>t.early===+e.target.value);show()};show()
}
function candleLab(){
 let sn=getSN(),arr=sn.events;
 tab('<div class=row><select id=snPick aria-label="Supernova">'+arr.map(t=>opt(t.event,t.aliases)).join('')+'</select><button onclick="locateSN(activeSN)">3D map →</button><button onclick="openField(21)">Host images</button></div><canvas id=snDiagram width=1020 height=680></canvas><p>Tap any dot. Redshift increases by a factor of ten at each full step. The light curve gives the distance modulus. Colors follow model lookback time, from blue to violet to orange.</p>','');
 let g=$('snDiagram').getContext('2d'),x=t=>88+(Math.log10(t.z)+3)*254,y=t=>603-(t.mu-27)*25;
 function draw(){
  let p=arr[activeSN];$('snPick').value=p.event;g.fillStyle='#060e1c';g.fillRect(0,0,1020,680);
  g.textAlign='left';g.font='22px system-ui';g.fillStyle='#bdccdc';g.fillText('Distance modulus  /  mag',30,37);
  for(let t=28;t<=48;t+=4){let v=y({mu:t});g.fillStyle='#25334a';g.fillRect(80,v,906,1);g.fillStyle='#acbed2';g.fillText(t,29,v+6)}
  g.textAlign='center';
  for(let z of [.001,.01,.1,1,2]){g.fillStyle='#acbed2';g.fillText(z,x({z}),625)}g.fillText('Corrected redshift',531,664);
  for(let a of arr){g.fillStyle=a.time>8?'#ffac6aaf':a.time>3?'#cbacf39c':'#85e5ef90';g.beginPath();g.arc(x(a),y(a),3.9,0,7);g.fill()}
  g.lineWidth=3;g.strokeStyle='#ffe5a9';g.beginPath();g.arc(x(p),y(p),14,0,7);g.stroke();
  let obs=sn.obs.filter(q=>q.event===activeSN);
  html('rhs','<div class=ey>Type Ia / Pantheon+</div><h2>'+p.name+'</h2>'+stat('Corrected redshift',fmt(p.z,5))+stat('RA · Dec',fmt(p.ra,4)+'° / '+fmt(p.dec,4)+'°')+stat('Lookback · Planck18',fmt(p.time,4)+' Gyr')+stat('Comoving · Planck18',fmt(p.d*1000,2)+' Mpc')+stat('Brightness distance',fmt(p.dL_mpc,2)+' Mpc')+stat('2MASS candidate',p.candidate||'—')+(p.candidate?stat('Separation',fmt(p.arcsec,1)+'″')+'<button onclick="snHost(activeSN)">Locate galaxy</button> ':'')+(p.sibling!=null?'<button onclick="siblingAt(activeSN)">Compare siblings</button>':'')+'<p>Light from this explosion has traveled for about '+fmt(p.time*1000,1)+' million years in this model. The brightness distance also reflects redshift and cosmic expansion.</p><div class=ey>Individual moduli · mag</div>'+obs.map(q=>stat(q.CID+' · survey '+q.IDSURVEY,fmt(q.MU_SH0ES,3)+' ± '+fmt(q.MU_SH0ES_ERR_DIAG,3))).join('')+'<p>1,701 observations grouped into 1,533 markers using sky position, date and redshift. The plot uses median SH0ES-calibrated modulus per group. Grouping can combine aliases. Error bars above are diagonal terms only.</p>')
 }
 $('snPick').onchange=e=>{activeSN=+e.target.value;draw()};
 $('snDiagram').onpointerdown=e=>{let r=g.canvas.getBoundingClientRect(),X=(e.clientX-r.left)*1020/r.width,Y=(e.clientY-r.top)*680/r.height,dist=t=>Math.hypot(x(t)-X,y(t)-Y);activeSN=arr.reduce((a,b)=>dist(b)<dist(a)?b:a).event;draw()};draw()
}
function solarMotionLab(){
 const s=load('sunspots'),options=[...new Set(s.tracks.map(t=>t.track))];
 let label='Dec A',forecast=false,drawTrail=true,detail=false,idx=5,request=0;
 tab('<div class=row><select aria-label="Choose sunspot" id=solarSpot>'+options.map(k=>opt(k,(k.startsWith('Dec')?'Dec 2026':'May 2024')+' · '+k.slice(-1))).join('')+'</select><button class=on id=solarTrail>Trail</button><button id=solarZoom>Inspect spot</button><button id=solarEnd>Last day</button><button onclick="openField(24)">Check predictions →</button></div><canvas id=sunPlate width=1024 height=1024 style="border-radius:14px;max-width:590px;margin:auto"></canvas><div class=row><button id=solarPrev aria-label="Earlier image">←</button><input type=range id=solarDay aria-label="Observation day" min=0 style="flex:1"><button id=solarNext aria-label="Later image">→</button><span id=solarStamp></span></div><div class=row><button id=solarForecast>Dec 12 forecast</button><button id=stripBtn>Compare close-ups</button></div><canvas id=stripSun width=960 height=350 style="margin-top:10px" hidden></canvas><p id=solarHint></p><p>SDO / HMI continuum · NASA, SDO and the HMI science team. The trail connects daily measurements. Small dark regions can evolve between observations.</p>','');
 const cv=$('sunPlate'),g=cv.getContext('2d');
 function show(){
  const series=s.tracks.filter(t=>t.track===label),tests=s.tests.filter(t=>t.track===label),r=tests.find(t=>t.cut===.62&&!t.dr),last=series.length-1;
  idx=clamp(idx,0,last);let v=series[idx],f=s.frames[v.stamp],img=new Image(),n=++request;
  let pred=load('forecast').find(k=>k.track===label);$('solarForecast').hidden=!pred;forecast=!!(forecast&&pred&&idx===last&&!detail);$('solarForecast').classList.toggle('on',forecast);
  $('solarDay').max=last;$('solarDay').value=idx;txt('solarStamp',f.observed.slice(0,10));txt('solarZoom',detail?'Full Sun':'Inspect spot');
  $('solarPrev').disabled=idx===0;$('solarNext').disabled=idx===last;
  img.onload=()=>{
   if(n!==request)return;
   let w=detail?112:1024,z=1024/w,bx=clamp(v.x-w/2,0,1024-w),by=clamp(v.y-w/2,0,1024-w),X=x=>(x-bx+.5)*z,Y=y=>(y-by+.5)*z;
   g.drawImage(img,bx,by,w,w,0,0,1024,1024);
   if(drawTrail){
    if(!detail){
     g.beginPath();for(let a of series.slice(0,idx+1))g.lineTo(X(a.x),Y(a.y));g.lineWidth=2.6;g.strokeStyle='#72f8e5ce';g.stroke();
     for(let a of series.slice(0,idx)){g.fillStyle='#72f8e5';g.beginPath();g.arc(X(a.x),Y(a.y),6,0,7);g.fill()}
    }
    g.strokeStyle='#74ffed';g.lineWidth=4;g.beginPath();g.arc(X(v.x),Y(v.y),detail?77:21,0,7);g.stroke();
    if(idx===last){
     let px=X(r.px),py=Y(r.py);g.beginPath();g.moveTo(px-15,py);g.lineTo(px+15,py);g.moveTo(px,py-15);g.lineTo(px,py+15);g.strokeStyle='#ffc579';g.lineWidth=4;g.stroke()
    }
   }
   if(forecast){
    let u=X(pred.x),v=Y(pred.y);g.beginPath();g.moveTo(u,v-17);g.lineTo(u+17,v);g.lineTo(u,v+17);g.lineTo(u-17,v);g.closePath();g.strokeStyle='#ebacff';g.lineWidth=4;g.stroke()
   }
   g.fillStyle='#050912db';g.fillRect(25,23,350,55);g.fillStyle='#e5fbff';g.font='25px monospace';g.fillText(f.observed.replace('T',' '),46,58);
   if(detail){g.fillStyle='#020819c9';g.fillRect(40,914,248,77);g.fillStyle='#d8f3f5';g.fillRect(62,933,20*z,4);g.fillText('20 pixels',62,972)}
  };img.src=load('sun'+v.stamp);
  txt('solarHint',forecast?'The violet diamond projects this spot to Dec 12 at 12:10 UTC, near pixel ('+fmt(pred.x,0)+', '+fmt(pred.y,0)+'). The underlying image is Dec 11. The spot may drift, split or vanish.':drawTrail?'Teal marks the measured center.'+(idx===last?' The amber cross predicts this day using earlier frames. Zoom in to compare.':' Step forward to see the final prediction.'):'Overlays hidden. Step between the original images.');
  const lat=fmt(Math.abs(r.latitude),1)+'° '+(r.latitude<0?'S':'N'),arc=r.speed_kms*v.delay_s;
  html('rhs','<div class=ey>Solar motion / '+r.n+' daily frames</div><h2>Sunspot at '+lat+'</h2>'+stat('Observed · UTC',f.observed.slice(11))+stat('Estimated emission · UTC','≈ '+v.emission.slice(11))+stat('Travel time',fmt(v.delay_s,1)+' s')+stat('Motion over that interval','≈ '+fmt(arc,0)+' km')+'<p>The light arrived about '+fmt(v.delay_s/60,2)+' minutes after leaving this part of the Sun. The distance along the surface assumes unchanged motion during that interval.</p>'+stat('As seen from Earth',fmt(r.synodic,2)+'° / day')+stat('Observer corrected',fmt(r.rate,2)+'° / day')+stat('Apparent rotation',fmt(r.apparent,2)+' days')+stat('Sidereal estimate',fmt(r.period,2)+' days')+stat('Along its latitude',fmt(r.speed_kms,2)+' km/s')+stat('Last-day miss',fmt(r.miss,2)+' px')+
  '<p>'+(label==='May C'?'This complex changes shape. Its larger prediction miss makes the inferred rate less reliable.':label==='Dec B'?'The dark core fades to seven detected pixels on the final day. The center is less secure.':'A full turn is extrapolated from a short track. Individual spots can drift independently of the surrounding plasma.')+'</p><details><summary>How stable is this measurement?</summary><p>Across '+tests.length+' complete fits varying contrast threshold and disk radius, the rate spans '+rangeText(tests.map(a=>a.rate))+'° per day. Omitting one date at a time gives '+fmt(r.omit_min,2)+' to '+fmt(r.omit_max,2)+'°. These are sensitivity checks.</p><p>The fit corrects the curved disk, solar tilt and Earth’s orbital motion. Earth’s center approximates the spacecraft. I selected the track after inspecting the sequence. The final position was omitted when fitting the prediction.</p></details><div class=row><button onclick="openGlobe(0)">Sun globe</button><button onclick="openField(15)">Crab expansion</button><button onclick="openField(19)">SN 1987A</button></div><a href="https://sdo.gsfc.nasa.gov/assets/img/browse/'+v.stamp.slice(0,4)+'/'+v.stamp.slice(4,6)+'/'+v.stamp.slice(6)+'/'+f.file+'" target=_blank rel=noopener>Original observation ↗</a>')
 }
 function strip(){
  const c=$('stripSun'),l=label;if(c.hidden)return;
  const shots=s.tracks.filter(t=>t.track===l),g=c.getContext('2d');g.fillStyle='#061020';g.fillRect(0,0,960,350);
  [shots[0],shots[Math.floor(shots.length/2)],shots.at(-1)].forEach((p,i)=>{let a=new Image();a.onload=()=>{if(label!==l||c.hidden)return;g.drawImage(a,p.x-48,p.y-48,96,96,320*i+4,0,312,312);g.fillStyle='#c5ebe7';g.font='22px system-ui';g.textAlign='center';g.fillText(s.frames[p.stamp].observed.slice(0,10),320*i+160,340)};a.src=load('sun'+p.stamp)})
 }
 $('stripBtn').onclick=e=>{$('stripSun').hidden=!$('stripSun').hidden;e.target.classList.toggle('on',!$('stripSun').hidden);strip()};
 $('solarForecast').onclick=()=>{forecast=!forecast;detail=false;idx=99;show()};
 $('solarSpot').onchange=e=>{label=e.target.value;idx=99;forecast=false;strip();show()};$('solarDay').oninput=e=>{idx=+e.target.value;show()};$('solarEnd').onclick=()=>{idx=99;show()};$('solarPrev').onclick=()=>{idx--;show()};$('solarNext').onclick=()=>{idx++;show()};
 $('solarTrail').onclick=e=>{drawTrail=!drawTrail;e.target.classList.toggle('on',drawTrail);show()};$('solarZoom').onclick=cv.onclick=()=>{detail=!detail;show()};show()
}
