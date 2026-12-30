// The coordinates persist when switching between cutouts, a physical model and the time map.
let cache31,D31=3400,event31=1680,eye31=0,frame31=4,place31=0,band31=0,shift31=0,returns31=0,double31=0,uds31=0;
function data31(){return cache31??=load('evidence31')}
function sheet31(){
 let a=data31().light,theta=a.theta,D=D31,t=(Date.parse(a.epochs[frame31]+'Z')-Date.UTC(2000,0,1,12))/31557600000+2000;
 let q=(t-event31)*.30660139,d=q*(2*D+q)/(2*(q+D*(1-cos(theta)))),z=D-d*cos(theta),r=d*sin(theta),b=D-z;
 let c=q+13.432364942*.30660139/365.25,L=(Math.acos(2*b*(D+c)/((D+c)**2+b*b-z*z))-theta)*206264.806;
 return {d,z,r,L,q}
}
function panel31(){
 let d=data31(),f=(a,n=2)=>a.toFixed(n),s=(x,y)=>'<div class=note28><b>'+x+'</b>'+y+'</div>',opts=list28,r,b,files;
 let link=(l,i)=>act28(l,'mode29('+i+')'),map=act28('On the 3D map','nav28(0)');
 if(view29===9){
  let a=sheet31(),k=d.light.scores[6];
  r='Echo geometry · '+event31+' flash<br><strong>'+f(Math.abs(a.z),1)+' pc '+(a.z<0?'behind':'in front of')+' Cas A</strong><br>'+f(a.r,1)+' pc across the sky · inferred';
  b=opts([[0,'Light'],[1,'Change'],[2,'Stars'],[3,'3D'],[4,'Detail']],eye31,'eye31')+
  (eye31===0||eye31===3?opts([[0,'Nov 3'],[1,'16'],[2,'29'],[3,'Dec 15'],[4,'28']],frame31,'frame31'):'')+
  s('Light received · Webb 2025',['F444W · five dates on one stretch. Bright folds change as a flash lights different dust.','Dec 28 less Dec 15 · brighter gold, fainter blue. Short-band stars masked.','F200W · Dec 28. For 311 star matches the median offset from Dec 15 is 0.014″.','Drag to orbit a local cut through the light path. The observer lies along +z. The gold ring shows the flat sheet intersection.','Dec 15 and 28 at the same sky position. Independent display stretches.'][eye31]+' GO 8527 · 350.25000°, +58.20111° ICRS.')+
  s('Change the flash and distance','Hold the sky angle fixed. The detour is '+f(a.q,1)+' pc. The illuminated point lies '+f(a.d,1)+' pc from Earth. The map changes with it.')+
  opts([[1680,'1680'],[1950,'1950']],event31,'event31')+opts([[3100,'3.1 kpc'],[3400,'3.4 kpc'],[3700,'3.7 kpc']],D31,'D31')+
  s('Prediction · next 13.43 days','A flat sheet perpendicular to the sightline predicts '+f(a.L,3)+'″ outward. The first three intervals instead predict 0.241″ from their median rate. These are shifts of illumination.')+
  s('The last pair checks the model','On Dec 15–28, the 1680 flat sheet scores '+f(k.actual,3)+' vs '+f(k.fixed,3)+' static. A 0.24″ shift scores '+f(k.max,3)+'. The empirical transfer beats static in 15/16 boxes, all directions tested in 11/16. A tilted surface or changing texture could imitate motion. The flash date stays uncertain.')+
  s('A test beyond this window','Try the next independent image near 17.9 milliarcsec per day. Compare a full 2D displacement field with fixed stars and sheets of different tilt. No later image used.')+
  map+link('Four paths through J1331',7)+act28('Orion motion','nav28(2)');
  files=['echo.csv','direction.csv','echo31.py']
 }else if(view29===10){
  let a=d.material[place31*2],u=place31?149:410;
  r=(place31?'Northern arm · stress test':'Central lane · selected marker')+'<br><strong>'+f(a.mid,3)+' heat / '+f(a.co,3)+' CO</strong><br>Paα proxy · rank agreement at '+a.n+' positions';
  b=opts([[0,'Center'],[1,'North']],place31,'place31')+opts([[0,'Composite'],[1,'Paα'],[2,'CO'],[3,'21 µm'],[4,'Stars'],[5,'Support']],band31,'band31')+
   s('M51 · 56″ · '+(place31?'202.461767°, +47.210786°':'202.469°, +47.195°'),['Red Paα proxy · green F2100W · blue CO. Each channel has its own stretch.','F187N less continuum from F150W and F200W. A 5% leakage trial corrects the broad band.','PAWS CO(1–0). Black gaps lack support.','F2100W includes warm dust from several possible heat sources.','Native Webb red F187N · green F200W · blue F150W.','Gold annulus spans radii 4–24″. Northern crop begins at 28.83″. Black CO gaps have no weight in the comparison.'][band31])+
   (place31?s('None of 476 lie in range','215 fall within both color and mid-IR ranges. All fail the radial test. Frozen central predictions have median predicted / measured CO of '+f(a.ratio,3)+'. No northern refit.'):s('Ring · 202.467038°, +47.201333°','Line proxy 5.85 MJy/sr exceeds 99.3% of the grid. The same spot shows strong 21 µm emission. Dust, stellar residuals and heating complicate the line interpretation.'))+
   s('Shift the line sample north','Keep CO fixed and use the same '+u+' places. The sky control changes the apparent match.')+
   opts([[-1,'South'],[0,'Aligned'],[1,'North +4.56″']],shift31,'shift31')+
   s('Offset trial · rank agreement','Paα '+f((place31?[-.010,.356,.497]:[-.015,.102,.180])[1+shift31],3)+' · Roman F158/F062 '+f((place31?[.044,.448,-.32]:[-.037,.536,.074])[1+shift31],3)+'. Try spatially resolved spectra before inferring a physical offset.')+
   opts([[7.59,'7.59 Mpc'],[8.4,'8.4 Mpc']],dist30,'dist30')+s('Projected lengths',f(dist30*4.84814*1.5,0)+' pc beam · '+f(dist30*4.84814*4.56,0)+' pc trial shift. The same distance feeds Gas and the light map. No age follows from this offset alone.')+link('Gas · test the original model',6)+map;
  files=['mline.csv','nline.csv','displaced.csv','lanes31.py']
 }else if(view29===11){
  let a=d.transient[2+Math.min(1,returns31)],p=d.phase;
  r=returns31===2?'F129 · program 1098<br><strong>r = 0.911</strong> · 64 added rows<br>Same visit and detector':'AT 2026aobq · Roman 1084<br><strong>+'+f(a.delta[1],1)+' nJy</strong> · aperture change<br>'+f(a.mad,1)+' nJy local scatter';
  b=opts([[0,'F158'],[1,'F087'],[2,'Clock']],returns31,'returns31')+
   (returns31===2?opts([[0,'103 min'],[1,'205 min']],double31,'double31')+s('Transfer · 136.353804°, −70.065093°','The 102.684 min forecast tracks new data. A double cycle permits unequal minima. Its residual/observed scatter is 0.400 versus 0.417 for one cycle. No samples at the two predicted minima.')+
   s('Control · WFI01','133 nearby comparisons reached at most r = 0.354. The target stayed within 0.03 pixel on each axis in the extension and has image flags 4096 or 4100. Test on another detector before assigning a period or a physical cause.')+link('Earlier phase fit',5):
   s('ICRS 264.343789°, +73.128312°','Registered 8.88″ fields with identical display stretch after sky removal. TNS report by the discovery team. Roman returned on Dec 22, 2026.')+
   s('Fixed 0.30″ radius','Difference of median images. '+a.above+' of '+a.n+' comparison apertures have equally large absolute changes. Omitting the edge placement leaves +'+(returns31?'116.9':'90.3')+' nJy. The sign survives 0.20–0.44″ and strict flags.')+
   s('Still open','A nearby bright star leaves structure. An aperture change cannot establish total flux, type, redshift or peak date. Repeat with host subtraction and a spectrum.'))+link('Other changing light',9)
  files=['epochs.csv','sensitivity.csv','forecast.csv','returns31.py']
 }else{
  let u=d.deep;
  r='UDS · 34.40000°, −5.20000°<br><strong>'+u.ref.length+' repeated peaks</strong><br>Roman 1400 × Webb 1837';
  b=opts([[0,'Roman'],[1,'Webb'],[2,'Overlay'],[3,'Arc']],uds31,'uds31')+
    s('Colors · 52.88″ field','Roman F213, F146, F087 or Webb F444W, F200W, F090W in red, green, blue. The small circle marks a bent feature. Inspect the arc at 12.16″ width.')+
    s('Three placements · Dec 23–27','Keep F146 peaks recovered on WFI15, WFI11 and WFI01 within 0.24″. Cyan marks those peaks. Cross-check public PRIMER images on their positive-weight footprints.')+
    s('Position test · 0.24″',u.scores.map(a=>'F'+a.key.slice(1).toUpperCase()+' · '+a.hits+'/'+a.n+' vs '+Math.max(...a.ctrl)+' shifted').join('<br>'))+
    s('Test the visual clue','From left to right, A–D give F444W/F200W of 3.31, 0.77, 1.66 and 0.51 at 0.28″. A and B still differ fourfold at 0.40″. This strains a simple identical-image interpretation. Dust, blends or different source regions could change the colors. Compare knot spectra and look for a foreground deflector and counterimages. No redshift or lens mass assigned.')+link('Known lens control',7)
  files=['deep.csv','knots.csv','sky31.py','arc31.py']
 }
 b=act28('Latest · waves and depth','mode29(13)')+b;
 let root='https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v31-data/research-data/v31/';
 html('detail','<div id=read28>'+r+'</div>'+b+'<p class=ref28>Parallax · Aaron South<br>'+['FIGURES.md',...files,'products.csv','README.md'].map(k=>'<a rel="noopener" target="_blank" href="'+root+k+'">'+k+' ↗</a>').join(' · ')+'</p>');queue()
}
function draw31(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip){
 let d=data31(),a=cyan28,b=gold28,z=Math.min(w*.90,h*.78)*zoom,l=X-z/2,y=Y-z/2;
 function photo(k,x=l,t=y,size=z){let id='photo31'+k,r=bit28[id];if(!r){r=bit28[id]=new Image();r.onload=queue;r.src=load(id)}
  if(r.naturalWidth)c.drawImage(r,x,t,size,size)}
 function title(t){label(w/2,top+16,t,'#d2e4f4',m?11:14,'center')}
 function ruler(q,t,x=l,u=y,size=z){let r=u+size-13;line(x+12,r,x+12+q*size,r,'#050c18',5);line(x+12,r,x+12+q*size,r,'#fff',2);label(x+12,r-6,t,'white',11);label(x+size-10,r,'E ←   N ↑','white',10,'right')}
 function pair(A,B,t1,t2,unit){
  let v=Math.min((w-50)*.5,h*.72)*zoom;if(m)v=Math.min(h*.394,w*.87)*zoom;
  for(let j of [0,1]){let x=X-v/2+(m?0:(j-.5)*(v+10)),p=Y-v/2+(m?(j-.5)*(v+10):0);
   photo([A,B][j],x,p,v);label(x+12,p+21,[t1,t2][j],j?b:a,13);ruler(1/unit,'1″',x,p,v);
   if(unit<10)dot(x+v/2,p+v/2,v*.063,j?b:a,false)
  }
 }
 if(view29===9){
  let e=sheet31(),k=[24,47,48,49,50][frame31],date=['03 NOV','16 NOV','29 NOV','15 DEC','28 DEC'][frame31];
  if(eye31===3){
   title('CAS A   /   FLASH AND DUST   ·   LOCAL PARSECS')
   let r=L*.006,P=q=>proj(q,r),last;
   for(let t=-60;t<=60;t+=10){line(...P([t,-60,0]).slice(0,2),...P([t,60,0]).slice(0,2),'#89b8e338');line(...P([-60,t,0]).slice(0,2),...P([60,t,0]).slice(0,2),'#89b8e338')}
   for(let t=0;t<=100;t++){let v=P([e.r*cos(t*.062832),e.r*sin(t*.062832),e.z]);if(last)line(last[0],last[1],v[0],v[1],b+'8a',1.4);last=v}
   let [u,v]=P([e.r,0,e.z]),[j,n]=P([0,0,67]),[rx,ry]=P([e.r,0,67]);
   line(X,Y,j,n,a,2,[4,4]);line(X,Y,u,v,b,2);line(u,v,rx,ry,b,2,[4,4]);halo(X,Y,a,7);halo(u,v,b,6);
   label(X+10,Y-9,'Cas A',a);label(u+10,v+18,'Dust',b);label(j,n-8,'To Earth',a,12,'center')
   chip(w/2,bottom-16,Math.abs(e.z).toFixed(1)+' pc '+(e.z<0?'behind':'in front')+' · drag to orbit',b)
  }else if(eye31===4){title('F444W   /   SAME 16″ PATCH');pair('detailold','detailnew','15 Dec','28 Dec',16)}
  else{
   title([date+' 2025     /     F444W     ·     56″','DEC 28  −  DEC 15    /    F444W','DEC 28    /    F200W    ·    STARS'][eye31])
   photo(['dust'+k,'change','short'][eye31]);ruler(10/56,'10″')
   if(eye31===0){
    let a1=d.light.ang,x=l+z*.80,u=y+z*.23,vx=z*.15*sin(a1),vy=z*.15*cos(a1);
    line(x,u,x+vx,u+vy,b,2);dot(x+vx,u+vy,3,b);label(x+2,u-9,'Outward',b,11,'center')
    c.strokeStyle='#ffeece9c';c.strokeRect(l+z*250/701,y+z*210/701,z*200/701,z*200/701);
   }
   chip(w/2,bottom-17,eye31===1?'Gold brighter   /   blue fainter':eye31===2?'311 matched stars  ·  0.014″':e.L.toFixed(2)+'″ flat sheet   /   0.24″ best shift',eye31===2?a:b)
  }
 }else if(view29===10){
  let key=place31?'n':'m';
  if(band31===5){
   let f=Math.min((w-36)/76,(h-72)/113)*zoom,x=X-8.845*f,u=Y+28.415*f;
   title('SUPPORT    /    PAWS CO   ·   NORTH UP');
   for(let i of [0,1]){let j=x+17.69*f*i,k=u-56.83*f*i;photo(i?'ngas':'mgas',j-28*f,k-28*f,56*f);c.strokeStyle=i?a:b;c.strokeRect(j-28*f,k-28*f,56*f,56*f);label(j-28*f+8,k-28*f+17,i?'North · extrapolation':'Central · fit',i?a:b,12)}
   for(let s of [4,24])dot(x,u,s*f,b,false)
   chip(w/2,bottom-14,'All northern positions beyond 24″',a)
  }else{
   title(['Paα   /   21 µm   /   CO','Paα PROXY   /   F187N EXCESS','CO(1–0)   /   1.5″ BEAM','DUST   /   F2100W','F187N   /   F200W   /   F150W'][band31])
   photo(key+['tri','pa','gas','hot','st'][band31]);ruler(10/56,'10″')
   let f=z/56.08,x=X+(place31?0:4.8*f),u=Y-(place31?0:22.8*f)
   dot(x,u,9,b,false);if(shift31){line(x,u,x,u-4.56*shift31*f,a,2);dot(x,u-4.56*shift31*f,6,a,false)}
   chip(w/2,bottom-15,place31?'Northern reference   ·   stress test':'Selected lane   ·   5.85 MJy/sr excess',b)
  }
 }else if(view29===11){
  if(returns31!==2){
   title('ROMAN   /   '+(returns31?'F087':'F158')+'   ·   AT 2026aobq');
   pair(returns31?'a12-06087':'a12-07158',returns31?'a12-22087':'a12-22158',returns31?'06 Dec':'07 Dec','22 Dec',8.88)
   chip(w/2,bottom-14,'0.30″ aperture   ·   +'+d.transient[2+returns31].delta[1].toFixed(1)+' nJy',b)
  }else{
   title('F129   /   64 NEW SAMPLES   ·   DEC 19–20');
   let v=d.phase,T=double31?2:1,px=x=>X+(.84*w*zoom)*(x-.5),py=y=>Y-y*h*10*zoom;
   for(let n of [-2,0,2]){line(px(0),py(.01*n),px(1),py(.01*n),'#7296be86');label(px(0),py(.01*n)-7,n+'%',a,12)}
   let last;
   for(let j=0;j<=200;j++){let x=j/200,u=px(x),r=py(-v.amp*cos(2*Math.PI*T*x));if(j)line(last[0],last[1],u,r,b,2);last=[u,r]}
   for(let [t,y,q,h] of v.points){let x=((t-v.minUT)/(T*v.period)%1+1)%1;dot(px(x),py(y),3,a);if(double31)dot(px(x),py(h),2,rose28)}
   label(X,Y+.34*h,'phase 0 → 1    /    '+(v.period*T).toFixed(2)+' min',b,13,'center');chip(w/2,bottom-16,double31?'Rose · alternating model':'Gold · prior fit     Cyan · added data',a)
  }
 }else{
  title(['ROMAN  /  DEC 2026','PRIMER  /  WEBB','F146 PEAKS ON PRIMER','CURVED GROUP  /  PRIMER'][uds31])
  photo(['uds','primer','primer','arc'][uds31]);ruler(uds31===3?2/12.16:10/52.88,uds31===3?'2″':'10″')
  if(uds31===2)for(let [v,u] of d.deep.ref)dot(l+z*(u+.5)/661,y+z*(v+.5)/661,4,a,false)
  if(uds31===3)for(let [tag,r,j] of [['A',315,114],['B',332,106],['C',354,95],['D',367,122]]){let x=l+z*(r-267.5)/152,u=y+z*(j-22.5)/152;dot(x,u,z*.025,b,false);label(x,u-14,tag,b,12,'center')}
  if(uds31!==3)dot(l+z*344/661,y+z*99/661,.055*z,b,false)
  chip(w/2,bottom-15,uds31===3?'Shape alone leaves depth open':'Position matches   ·   distances unknown',b)
 }
}
