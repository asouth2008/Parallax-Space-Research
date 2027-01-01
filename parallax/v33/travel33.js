// Parallax · Aaron South. Travel times and distances are separate quantities.
let memory33,face33=0,index33=1,source33=2,pair33=3,plate33=0,peak33=0,part33=0,beam33=6,gas33=0,clip33=0,wide33=1,pulse33=0;
function data33(){return memory33??=load('evidence33')}
function path33(){
 let d=data33().quad,g=d.models[3*source33+index33],s=d.screen.find(x=>x.D===far28&&x.baryon===star29)||d.screen[1];
 return {d,g,s,delay:g.days[pair33],obs:d.test[pair33-1],unc:d.error[pair33-1]}
}
function panel33(){
 let d=data33(),f=(v,n=2)=>Number(v).toFixed(n),o=list28,s=(l,x)=>'<div class=note28><b>'+l+'</b>'+x+'</div>',go=(l,i)=>act28(l,'mode29('+i+')'),r,b,files;
 if(view29===17){
  let {g,s:u,delay:t,obs:e,unc:j}=path33(),a=d.quad,q=a.rows[4];
  r='PS J0147+4630 · 29 Dec 2026<br><strong>'+(' ABCD'.trim()[pair33])+' minus A · '+f(t,1)+' days</strong><br>Measured '+f(e,1)+' ± '+f(j,1)+' d · observer frame';
  b=o([[0,'Composite'],[1,'1.5 µm'],[2,'3.56 µm'],[3,'Rays'],[4,'M31 halo']],face33,'face33')+
   s('Follow one flicker','A, B, C and D are four images of one quasar. G is the deflector. Set the density exponent γ in ρ ∝ r⁻ᵞ and compare the clock with 2017–22 monitoring. Negative means earlier.')+
   o([[0,'1.75'],[1,'2.00'],[2,'2.25']],index33,'index33')+o([[1,'B − A'],[2,'C − A'],[3,'D − A']],pair33,'pair33')+
   s('Fit positions only','Circular power law plus shear. Residual '+f(g.rms*1000,1)+' mas in the source plane. Projected mass '+f(g.mass/1e12,3)+' trillion M☉ within '+f(g.kpc,1)+' kpc. The stellar dispersion is 313 ± 14 km/s. Equivalent isothermal scale '+f(g.sis,0)+' km/s. No dark fraction measured.')+
   o([[2,'Gaia + HST'],[0,'Webb 150'],[1,'Webb 356']],source33,'source33')+
   s('Image limits','G · '+f(q.RA,6)+'°, +'+f(q.Dec,6)+'°. NIRCam GO 9637. F356W has masked cores. Fit wings. The ring is the model scale. Moving G by 40 mas gives D − A from '+a.models[6+index33].offset.map(v=>f(v,0)).join(' to ')+' d on the historical positions. Shear and ellipticity can trade off.')+
   s('Light received together','Quasar z 2.357 · 10.73 Gyr back. Lens z 0.678 · 6.18 Gyr back. The predicted source clock separation is '+f(Math.abs(t)/3.357,1)+' days after dilation. These epochs do not locate either object today.')+
   s('Our foreground','M31 lies 12.71° away. The rays pass '+f(u.impact,1)+' kpc from its center in projection. Extrapolating its v29 NFW fit gives κ ≈ '+f(u.kappa*1e6)+' × 10⁻⁶. That scale cannot repair a weeks-long error. M31 controls also feed the earlier mass comparison.')+
   o([[761,'761 kpc'],[784,'784 kpc']],far28,'far28')+o([[.7,'0.7×'],[1,'1×'],[1.3,'1.3×']],star29,'star29')+go('M31 mass',2)+go('J1331 comparison',7);
  files=['sight.csv','screen.csv','quad.json','rays33.py']
 }else if(view29===18){
  let a=d.dragon,p=a.rows[peak33];
  r='Abell 370 · 24 → 29 Dec 2025<br><strong>'+f(a.dt,3)+' days apart</strong><br>'+f(a.dt/1.725,3)+' rest days if on the z 0.725 arc';
  b=o([[0,'Cluster'],[1,'Arc'],[2,'Dec 24'],[3,'Dec 29'],[4,'Residual']],plate33,'plate33')+
   o([[0,'Peak 1'],[1,'Peak 2'],[2,'Peak 3']],peak33,'peak33')+
   s('A search inside the arc strip',f(p.ra,6)+'°, '+f(p.dec,6)+'°. Cluster lens · NIRCam 9371 and 7345. F200W registered on 488 peaks, median raw offset 5.8 mas. Two visits released in Dec 2026. Red residual marks brighter later, blue marks fainter.')+
   s('Try a coarser blur','F200W contrast '+f(p.diff200_15,4)+' MJy/sr. Empirical score '+f(p.score200_15,1)+' → '+f(p.score200_24,1)+' for 0.15″ → 0.24″ smoothing. F115W gives '+f(p.score115_15,1)+' and has visible striping. These are ranked, post-selection diagnostics.')+
   s('What could be changing?','The two top residuals straddle bright structure. A small PSF error can do that. Even peak 3 lacks short-band corroboration. Check separate integrations and a third epoch before attributing a signal to microlensing.')+go('Back to the quasar',17);
  files=['peaks.csv','knots.csv','dragon33.py','control33.py']
 }else if(view29===19){
  let a=d.rim,get=k=>a.summary.find(v=>v.beam===beam33&&v.band===k),v=get('Xsoft'),q=d.stress.filter(x=>x.field===(gas33?'n':'m')&&x.weight===.25&&x.growth===clip33),rho=q[wide33];
  r=part33===5?'M51 · '+(gas33?'north · extrapolation':'central field')+'<br><strong>ρ '+f(rho.rho,3)+' vs '+f(q[3].rho,3)+'</strong><br>CO vs warm dust · '+rho.n+' positions':'M33 · 23.531935°, +30.774572°<br><strong>'+f(triD32*a.arc*1000/206264.806,1)+' pc projected</strong><br>Rim center → L10-094 at PA 62.47°';
  b=o([[0,'X-ray mix'],[1,'Webb'],[2,'Hubble'],[3,'Smoothed'],[4,'Both SNRs'],[5,'M51 check']],part33,'part33')+(part33===5?
   o([[0,'Center'],[1,'North']],gas33,'gas33')+o([[0,'Standard'],[1,'Tight mask']],clip33,'clip33')+o([[0,'Native'],[1,'1.5″'],[2,'Wider line']],wide33,'wide33')+
   s('Does hydrogen trace gas?','Rank association of Paα proxy with CO spans '+f(rho.low,3)+' to '+f(rho.high,3)+' when dropping one block. F2100W stays stronger. Tight mask raises CO support and central exclusion. Native samples use the 1.16″ × 0.97″ CO beam. Wider line doubles ±30 km/s.')+
   s('Reused fields','Off-marker only. Northern rows lie outside the original radius range. This tests sensitivity without fitting to the northern outcome. Common illumination or extinction can mimic a sequence.')+go('Gas rotation',15)+go('Continuum test',10):
   o([[0,'Native'],[6,'6″'],[8,'8″']],beam33,'beam33')+
   s('Which tracers agree?','L10-094 / XMM244 · 23.534875°, +30.775889°. Soft X-rays rank '+v.rank+'/12 at '+f(v.value/v.median,1)+'× the control median. Hα '+get('Ha').rank+'/12, radio '+get('L').rank+'/12 and '+get('C').rank+'/12, Webb 7.7 µm '+get('M77').rank+'/12. The beam options change aperture ranks. Images show fixed native or indicated smoothing.')+
   s('Remove the overlap','Excluding 30–90° leaves 7/10 sectors brighter at 7.7 µm than the mean of the flanking rings. A second remnant lies farther NE. The remaining arcs may be separate clouds. Test for split line profiles through the center.')+
   o([[780,'780 kpc'],[809,'809 kpc'],[850,'850 kpc']],triD32,'triD32')+
   s('Shared with the 3D map','At '+triD32+' kpc, the apparent 9″ radius would require '+f(triD32*9000/206264.806*.09778,2)+' Myr at a constant 10 km/s. No expansion measured.')+go('Rim sectors',16));
  files=part33===5?['windows.csv','stress.csv','control33.py']:['rim.csv','rim.json','rim33.py']
 }else{
  let q=d.session,a=q.top;
  r='Roman F129 · 29–31 Dec 2026<br><strong>'+f(a.period,3)+' h failed the test</strong><br>Later error +'+f(-a.test*100,1)+'% vs fixed flux';
  b=o([[0,'Time'],[1,'Aperture'],[2,'Low'],[3,'High'],[4,'Polar field'],[5,'v32 correction']],pulse33,'pulse33')+
   s('A held-out time window','84.087344°, −33.657305°. Search 380 frequencies for '+q.n+' references. The strongest wave explains 25% in the first window. Freeze it. Among 127 later exposures in the sequence, 111 clean measurements give a larger squared error. Alternative apertures worsen by 15% and 19%.')+
   s('The v32 position changed','Row and column were swapped. Replaying the four apertures places the outlier at 84.077009°, −33.602878°. The earlier PSF test used a different star 32.13″ away. No detection within 0.12″ in 227 catalogs. The background changes with aperture. No reliable light curve.')+
   s('Where the test stops','The 5th–95th detector range spans only 0.43 × 0.17 pixels. Low and High are forecast phases, shown with their own display stretches. GO 1098 WFI09. An independent placement could reject detector effects. The old WFI01 clock still has the same 254 F129 records.')+
   s('A separate sightline','GO 1042 WFI09 · 268.193635°, +65.098620°. A Dec 31 calibration pair, 126 seconds apart. 277 reciprocal peaks vs 90 shifted. Speckle and masked cores limit color claims. Neither field has an assigned distance.')+go('Older clock',5)+go('Cas A forecast',13);
  files=['swap.json','swap33.py','series.csv','series33.py','stamp33.py','training.csv']
 }
 let root='https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v33-data/research-data/v33/';
 html('detail','<div id=read28>'+r+'</div>'+b+act28('3D map','nav28(0)')+'<p class=ref28>Parallax · Aaron South<br>'+['FIGURES.md',...files,'products.csv','README.md'].map(k=>'<a rel="noopener" target="_blank" href="'+root+k+'">'+k+' ↗</a>').join(' · ')+'</p>');queue()
}
function draw33(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip){
 const d=data33(),a=cyan28,b=gold28,p='#ff9485',f=(x,n=1)=>Number(x).toFixed(n),z=Math.min(w*.93,h-82)*zoom,l=X-z/2,y=Y-z/2;
 function title(t){label(w/2,top+14,t,'#dceefe',m?11:14,'center')}
 function end(t){chip(w/2,bottom-13,t,a)}
 function photo(k,x=l,t=y,size=z){
  let id=(k==='mtri'||k==='ntri'?'photo31':'photo33')+k,r=bit28[id];
  if(!r){r=bit28[id]=new Image();r.onload=queue;r.src=load(id)}
  if(r.naturalWidth)c.drawImage(r,x,t,size,size)
 }
 function circle(x,t,r,col,name){
  dot(x,t,r,'#040917',false);dot(x,t,r+1,col,false);
  if(name)chip(x,t-r-16,name,col)
 }
 function bar(t,len){let v=y+z-18;line(l+10,v,l+10+z*len,v,'black',5);line(l+10,v,l+10+z*len,v,'white',2);chip(l+30,v-17,t,'white');chip(l+z-45,v-7,'N ↑  E ←','#fff')}
 if(view29===17){
  let {d:q,g,s,delay:t,obs:u,unc:r}=path33(),rows=q.rows.slice(0,5),k=rows[4];
  if(face33<3){
   title(['NIRCam   /   F356W + F150W   ·   7.2″','F150W   /   image positions','F356W   /   missing core pixels in black'][face33])
   photo(['rays','short','long'][face33]);
   c.save();c.setLineDash([4,6]);dot(X+z*k.west/7.2,Y-z*k.north/7.2,g.theta*z/7.2,'#97ecdcc4',false);c.restore();
   for(let [i,v]of rows.entries()){
    let x=X+z*v.west/7.2,j=Y-z*v.north/7.2,color=i===pair33?b:i===4?a:'#eff6ff';
    dot(x,j,z*.034,color,false);chip(x+(i===4?-28:0),j+(i===3?1:-1)*(i===4?21:z*.034+17),v.image,color)
   }
   bar('1″',1/7.2)
  }else if(face33===3){
   title('Rotate paths   ·   comoving axis   /   transverse offsets enlarged')
   let pt=(x,u,v)=>proj([x,u,v],z*.51),E=pt(-1,0,0),Q=pt(1,g.beta[0]*.25,g.beta[1]*.25),G=pt(-.137,0,0)
   for(let i=0;i<=20;i++){let v=i*Math.PI/10,e=pt(-.137,.64*cos(v),.64*sin(v));line(...G.slice(0,2),...e.slice(0,2),'#769bcd4a')}
   for(let [i,n]of rows.slice(0,4).entries()){
    let v=pt(-.137,.25*(n.west-k.west),.25*(n.north-k.north)),col=i===pair33?b:i===0?a:'#a6b7df85'
    for(let f of [E,Q])line(f[0],f[1],v[0],v[1],col,i===pair33?3:1.5)
    dot(v[0],v[1],4,col);label(v[0]+6,v[1]-8,n.image,col)
   }
   for(let [v,name,c]of [[E,'Earth',a],[Q,'10.73 Gyr',b],[G,'6.18 Gyr','#d2dbfc']]){halo(v[0],v[1],c);chip(v[0],v[1]+28,name,c)}
  }else{
   title('Foreground test   /   top-down projection in kpc')
   let step=z/1010,x=X-z*.43,v=Y+z*.12,j=x+s.range*step,h=v-s.impact*step
   for(let [i,q] of [[100,'#738abc69'],[200,'#738abc45']])dot(j,h,i*step,q,false)
   line(x,v,X+z*.47,v,a,2);line(j,v,j,h,b,2,[4,3]);line(x,v,j,h,'#e0bb8677')
   halo(x,v,a);chip(x+12,v+28,'Earth',a);halo(j,h,b);chip(j,h-24,'M31',b);chip(j-12,v+28,f(s.impact)+' kpc',b)
   chip(X,v-16,'To PS J0147',a);chip(X,Y+z*.32,'A to D   ·   '+f(s.a_d_pc,2)+' pc at closest pass',b)
  }
  end('γ '+f(g.slope,2)+'    '+('ABCD'[pair33])+'−A   '+f(t)+' d   /   observed '+f(u)+' ± '+f(r))
 }else if(view29===18){
  let j=plate33,k=d.dragon.rows[peak33]
  title(['Abell 370  /  3.56 · 2.0 · 1.15 µm','Dragon arc  /  registered three-band view','F200W  /  24 Dec 2025','F200W  /  29 Dec 2025','F200W score  /  red brighter · blue fainter'][j])
  photo(['cluster','wing','wing0','wing1','change'][j])
  let u=j?26:86.4,x=X+(k.x-(j?15:0))*z/u,v=Y+(k.y-(j?24:0))*z/u
  if(!j){c.strokeStyle=a;c.strokeRect(X+2*z/u,Y+11*z/u,26*z/u,26*z/u)}
  circle(x,v,Math.max(6,z*.018),b,String(peak33+1));bar(j?'4″':'10″',(j?4:10)/u)
  end('F200W   '+f(k.score200_15)+' → '+f(k.score200_24)+'   ·   F115W   '+f(k.score115_15))
 }else if(view29===19){
  let j=part33,k=d.rim
  title(['[S II] · Hα · soft X-rays','MIRI   /   21 · 10 · 7.7 µm','ACS   /   F814W + F475W','6″ trial   /   7.7 µm · Hα · soft X-rays','L10-094 and L10-095   /   83.2″','M51   /   Paα proxy · warm dust · CO'][j])
  photo(['shocks','dust','opt','joint','wide',gas33?'ntri':'mtri'][j])
  if(j===5){
   let q=d.stress.filter(x=>x.field===(gas33?'n':'m')&&x.weight===.25&&x.growth===clip33)
   end((gas33?'North':'Central')+'   ρ CO '+f(q[wide33].rho,3)+'   ·   warm dust '+f(q[3].rho,3));bar('10″',10/56)
  }else{
   let v=z/(j===4?83.2:36),x=X+(j===4?9.28*v:0),u=Y+(j===4?18*v:0)
   c.save();c.setLineDash([4,5]);dot(x,u,9*v,a,false);c.restore()
   if(j<4)for(let i=1;i<12;i++){let t=(k.pa+30*i)*Math.PI/180;dot(x-k.arc*v*sin(t),u-k.arc*v*cos(t),2.52*v,'#fffd',false)}
   if(j===4)circle(x-v*k.D[0],u-v*k.D[1],2.9*v,p,'095')
   circle(x-v*k.A[0],u-v*k.A[1],2.52*v,b,'094');bar('5″',5*v/z)
   end('Soft X  #1   ·   7.7 µm  #'+k.summary.find(t=>t.beam===beam33&&t.band==='M77').rank+'   /   12   ·   '+(beam33?beam33+'″':'native'))
  }
 }else{
  let q=d.session,e=q.top,j=pulse33
  if(j<2){
   title('F129   /   fixed wave in gold   ·   '+(j?'0.4″ aperture':'PSF photometry'))
   let x=t=>X+z*(t/54-.45),v=t=>Y-z*Math.max(-.33,Math.min(.33,(t-1)*5)),wave=t=>e.coef[0]+e.coef[1]*cos(2*Math.PI*t/e.period)+e.coef[2]*sin(2*Math.PI*t/e.period)
   c.fillStyle='#80bac513';c.fillRect(x(24),v(1.06),x(49)-x(24),v(.94)-v(1.06))
   for(let t of [.96,1,1.04]){line(x(0),v(t),x(49),v(t),'#7899b788');label(x(0),v(t)-6,t.toFixed(2),'#fff',11)}
   for(let i=0;i<49;i+=.1)line(x(i),v(wave(i)),x(i+.1),v(wave(i+.1)),b,2)
   for(let [t,u]of j?q.ap:q.psf)dot(x(t),v(u),2.3,t<24?a:p)
   for(let [i,n,k]of [[10,'Search',a],[37,'Later data',p]])chip(x(i),v(1.055),n,k)
   for(let t=0;t<49;t+=12)label(x(t),v(.94)+18,t+' h','#fff',11,'center')
   end('Flat wins   ·   '+f(-(j?e.aper4:e.test)*100)+'% more squared error')
  }else{
   title(j===5?'Corrected aperture   /   7-frame WFI09 median':j===4?'GO 1042   /   F184 + F146   ·   31 Dec 2026':'F129   /   '+(j===2?'predicted low · 0267':'predicted high · 0327'))
   photo(j===5?'swap':j===4?'pole':j===2?'tile120':'tile150');if(j!==4)circle(X,Y,z*.035,b)
   bar('5″',5/(j===5?17.6:j===4?86.4:28.8));end(j===5?'No 0.12″ catalog match   /   227 exposures':j===4?'277 matches   ·   90 displaced':'Same detector position   /   separate exposures')
  }
 }
}
