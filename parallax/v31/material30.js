// M51 and J1331 reuse the atlas time cut, map camera, focus routes and offline payload cache.
let cache30,band30=0,co30=1,dist30=8.4,width30=0,fit30='both',test30=0,cos30=0,sheet30=1,ml30=2.5,sky30=0,sector30=-1;
function data30(){return cache30??=load('evidence30')}
function run30(){return data30().gas.find(a=>a.run===(width30?width30+'_'+dist30:'sky'))}
function panel30(){
 let d=data30(),f=(v,n=2)=>v.toFixed(n),s=(x,y)=>'<div class=note28><b>'+x+'</b>'+y+'</div>',r,b,g=run30(),files,opts=list28;
 const link=(i,l)=>act28(l,'mode29('+i+')')
 if(view29===6){
  let pred=g['at_'+fit30],improve=100*(1-g.both/g.webb),m=d.fold[sector30];
  r='M51 · CO(1–0) at the ring<br><strong>'+f(pred,0)+' predicted / '+f(g.lane,0)+' seen</strong><br>K km/s · withheld from training';
  b=opts([[0,'Split'],[1,'Roman'],[2,'Color'],[3,'Webb'],[4,'Heat']],band30,'band30')+opts([[1,'CO'],[0,'No CO']],co30,'co30')+
   s('North up · east left · 56″',['F158 to F062   /   F2100W, F1130W, corrected F770W','F158 to F062 · shorter wavelengths in blue','Gold means redder F158/F062 than its ring median','7.7 µm less 0.22 × 3 µm','Red 21 · green 11.3 · blue corrected 7.7 µm'][band30]+'. Cyan 75 and gold 150 K km/s. Shaded gaps have low CO support. Display contours stay at 1.5″.')+
   s('Predict the gas','Every fit adjusts for projected radius. Select the extra input.')+opts([['webb','7.7 µm'],['roman','Roman color'],['both','Both'],['all','All IR']],fit30,'fit30')+
   s('Resolution experiment',f(g.fwhm)+'″ ≈ '+f(g.fwhm*4.84814*dist30,0)+' pc. Distance also moves M51 on the time map.')+opts([[0,'1.5″'],[60,'60 pc'],[100,'100 pc']],width30,'width30')+opts([[8.4,'8.4 Mpc'],[7.59,'7.59 Mpc']],dist30,'dist30')+
   s('Error across '+g.n+' positions',f(g[fit30],3)+' rms in ln CO. Adding Roman to 7.7 µm cuts error '+f(improve,1)+'% and helps in '+g.better+'/8 sectors. The ring falls short of the joint prediction. At 1.5″, 15% of the grid has a larger negative miss.')+
   (width30?'':opts([[-1,'All'],...d.fold.map((r,i)=>[i,String(i+1)])],sector30,'sector30')+(m?s('Sector '+(sector30+1)+' · '+m.n+' places','Webb '+f(m.webb,3)+' → both '+f(m.both,3)+' log error. Training excluded this sector plus a two-beam buffer.'):''))
   +s('A local clue · ICRS','202.467038°, +47.201333°. At 1.5″ the 21 to corrected 7.7 µm ratio is 1.69 vs 0.94 across the grid. Dust in front of stars can redden the lane while local heating brightens Webb. Test the mismatch with velocity-resolved CO and a recombination line. No unique mass or encounter history.')+
   s('Cross-check','At 1.5″ the gain vanishes after a 3.84″ shift. A 0.32″ shift can tie the aligned fit. The MIRI–CO relation was studied by Padave et al. The Roman increment is tested here.')+
   link(10,'Hydrogen →')+link(4,'Original images →')+link(8,'Other fields →')+link(7,'Light bending →')+s('Received light','Roman 1089 · Dec 2026. Webb 1783 & 3435 · 2023–24. IRAM PAWS · Schinnerer & Pety et al. · 2009–10 data, released 2013.')
  files=['sightlines.csv','robustness.csv','gas30.py']
 }else if(view29===7){
  let l=d.lens,u=l.epochs[cos30],t=l.images[1][u.model]*sheet30;
  r='J1331 · '+['light left after subtraction','foreground and arcs','slit velocities','model arrival times'][test30]+'<br><strong>'+['Four image positions','0.91″ Einstein radius','The inner sign flips',f(t)+' days from C to B'][test30]+'</strong><br>ICRS 202.91800°, +36.46999°'
  b=opts([[0,'Residual'],[1,'Hubble'],[2,'Motion'],[3,'Clocks']],test30,'test30')+
    (test30<2?s('HST · 7 Mar 2009 · 4″ square','WFPC2 11978. '+(test30?'F814W, F606W and F450W.':'F450W minus smooth elliptical light. Central 0.35″ masked.')+' Marks use Table 4, north up and east left. Dashed fitted radius ±0.02″. A, B, C, D rank 3, 1, 1, 1 among 24 angles.')+s('Trace the four rays','Source scatter 0.029″ with the published potential vs 0.087″ circular. Image radii range from 0.71″ to 1.06″.'):'')+
    (test30===3?s('A hypothetical source flash','Select a cosmology. The map uses its comoving radii and lookbacks. A mass sheet transformation rescales the source and delays while preserving image positions.')+opts([[0,'WMAP5'],[1,'Planck18']],cos30,'cos30')+opts([[.8,'0.8×'],[1,'1×'],[1.2,'1.2×']],sheet30,'sheet30')+
    s('Light received together','Lens '+f(u.lens[0],3)+' Gyr ago at z 0.113. Source '+f(u.source[0],3)+' Gyr ago at z 0.254. These are distinct emission eras. No flash measured.')+
    s('Circular critical mass',f(u.mass)+' × 10¹⁰ M☉ at 0.91″ in '+u.model+'. Distances differ from the paper’s adopted scale. Short delay ordering is fragile.'):'')+
    s('Keck · motion along the slit','At positive 1.26″, −32 ± 5 km/s. At 2.83″, +60 ± 10. The opposite side reverses too. Only one component is measured. Outer dispersion remains difficult to fit.')+
    s('Inside the same cylinder','Trick et al. lens 7.77 ± 0.33 vs dynamical 7.49 in 10¹⁰ M☉. Change stellar I-band mass per light at their fixed scale. Try 2.5 (Chabrier), 4.7 (Salpeter) or 5.56 (all mass follows light).')+
    opts([[2.5,'2.5'],[4.7,'4.7'],[5.56,'5.56']],ml30,'ml30')+
    s(f(100*(1-ml30*l.light/7.77),1)+'% left after stars','Integrated light '+f(l.light,3)+' × 10¹⁰ L☉. Gas, stellar calibration and lens assumptions matter. Remainder is not an identified halo. Test with a 2D velocity field.')+
    link(1,'Compare M31 tilt →')+link(6,'M51 →')+s('Model and observations','Trick, van de Ven & Dutton · Keck from Dutton et al., digitized Fig. 1d. Hubble NASA/ESA via MAST.')
  files=['rays.csv','slit.csv','lens30.py']
 }else{
  r='Other sightlines · ICRS<br><strong>'+['MIRI · first visit','MIRI · return','Diffuse ribbons','Roman · field edge'][sky30]+'</strong><br>'+['24.17613°, +15.75080°','24.17613°, +15.75080°','350.25°, +58.20111°','180.437°, −18.591°'][sky30]
  b=opts([[0,'Visit A'],[1,'Visit B'],[2,'4.44 µm'],[3,'Roman']],sky30,'sky30')+
   s('North up · east left',sky30<2?'Webb 8564 · 15, 12.8, 5.6 µm · Dec 18–19, 2025. Released Dec 19, 2026. Compare only common sky. Stripes, edge loss and speckles complicate faint features.':sky30===2?'Webb 8527 · 4.44 µm in yellow and 2 µm in blue. Exposed Dec 15, 2025. Released Dec 16, 2026. Broad ribbons at 4.44 µm warrant line and continuum filters.':'Roman 1089 WFI09 · F184, F087, F062 on Dec 16, 2026. The bright star repeats with spikes. Gaps include detector and quality masks.')+
   s('Repeatability of the rim','Rank agreement at 12.8 µm is 0.993 in 691 common boxes vs ≤0.753 displaced by 2.8″. Extended structure repeats. This test cannot establish variability or distance.')+link(6,'Return to M51')+link(5,'Roman clock →')+link(9,'Five echoes →')
  files=['repeat.csv','coverage.csv','records30.py']
 }
 let base='https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v30-data/research-data/v30/'
 html('detail','<div id=read28>'+r+'</div>'+b+'<p class=ref28>Aaron South · Parallax v30<br>'+['FIGURES.md',...files,'products.csv','README.md'].map(k=>'<a rel="noopener" target="_blank" href="'+base+k+'">'+k+' ↗</a>').join(' · ')+'</p>');queue()
}
function draw30(c,m,w,top,bottom,h,X,Y,L,label,line,dot,halo,proj,chip){
 let d=data30(),a=cyan28,b=gold28,z=Math.min(w*.90,h*.77)*zoom,l=X-z/2,y=Y-z/2;
 function photo(k){let id='photo30'+k,r=bit28[id];if(!r){r=bit28[id]=new Image();r.onload=queue;r.src=load(id)}
  if(r.naturalWidth)c.drawImage(r,l,y,z,z)}
 function title(t){label(w/2,top+16,t,'#d2e4f4',m?11:14,'center')}
 function ruler(q,t){
  let x=l+12,r=y+z-14;line(x,r,x+q*z,r,'#050c18',5);line(x,r,x+q*z,r,'#fff',2);label(x,r-7,t,'white',11);label(l+z-10,r,'E ←    N ↑','white',11,'right')
 }
 if(view29===6){
  let g=run30(),r=56.08,f=z/r,p=g['at_'+fit30],x=X+4.8*f,u=Y-22.8*f;
  title(['ROMAN   /   2026        ×        WEBB   /   2023–24','ROMAN   /   F158 • F062','RING RESIDUAL   /   F158 ÷ F062','WEBB   /   F770W − 0.22 F300M','WEBB   /   21 • 11.3 • 7.7 µm'][band30])
  if(!band30){
   photo('lane');c.save();c.beginPath();c.rect(X,y,z/2,z);c.clip();photo('heat');c.restore();line(X,y,X,y+z,'#ffffff88')
  }else photo(['','lane','color','aromatic','heat'][band30])
  if(co30)photo('gas')
  if(!width30&&sector30>=0){
   let t=Math.PI*.25*sector30;c.beginPath();c.moveTo(X,Y);c.arc(X,Y,24*f,Math.PI+t,Math.PI+t+Math.PI/4);c.closePath();c.strokeStyle='white';c.fillStyle='#a6cffa42';c.fill();c.stroke()
  }
  ruler(10/r,'10″  ·  '+Math.round(48.481*dist30)+' pc')
  dot(x,u,Math.max(6,f*g.fwhm/2)+2,'#010911',false);dot(x,u,Math.max(6,f*g.fwhm/2),'#fff',false)
  line(x+7,u,x+18,u+13,'white',1.4);label(x+20,u+18,'CO '+Math.round(g.lane),'#fff',12)
  if(co30){label(l+10,y+17,'75',a,12);label(l+34,y+17,'150',b,12)}
  label(w/2,Math.min(bottom-42,Y+z/2+21),'CO   '+Math.round(p)+' predicted   /   '+Math.round(g.lane)+' measured   ·   K km/s',b,m?11:13,'center')
  chip(w/2,bottom-13,(m?'Ring':'Ring · ICRS')+'   202.467038°  +47.201333°',a)
 }else if(view29===7){
  let u=d.lens.epochs[cos30],t=sheet30*u.delayScale
  if(test30<2){
   title(test30?'HUBBLE   /   I • V • B':'F450W   /   FOREGROUND SUBTRACTED')
   photo(test30?'lens':'blue');ruler(.125,'0.5″')
   c.setLineDash([4,5]);dot(X,Y,z*.91/4,b,false);c.setLineDash([])
   for(let r of d.points){
    let x=X-z*r.east/4,v=Y-z*r.north/4;dot(x,v,.12*z/4,a,false)
    label(x+.04*z,v-9,r.image,a,15)
   }
   chip(w/2,bottom-14,'0.91″ fit   ·   0.71–1.06″ images',b)
  }else if(test30===2){
   title('KECK   /   MAJOR AXIS   ·   km/s')
   let U=x=>X+x*z/21,V=v=>Y-v*z/720;
   for(let k of [-200,-100,0,100,200]){line(l,V(k),l+z,V(k),k?'#6384a54b':'#9fc7e5');label(l,V(k)-5,String(k),'#c7daea',10)}
   for(let k of [-8,-4,0,4,8]){line(U(k),V(255),U(k),V(-250),'#7996ad4b');label(U(k),V(-250)+12,k+'″','#c7daea',12,'center')}
   for(let j of [-1,1])line(U(j*.91),V(250),U(j*.91),V(-250),b,1,[3,4])
   for(let r of d.slit){let x=U(r.R);line(x,V(r.V+r.dV),x,V(r.V-r.dV),'#fff',2);dot(x,V(r.V),4,r.V>0?'#ff947e':'#70c3ff');dot(x,V(r.sigma),3,a,false)}
   label(X,V(270),'● line of sight     ○ dispersion     ⋮ lens',a,12,'center')
   chip(w/2,bottom-13,(100*(1-ml30*d.lens.light/7.77)).toFixed(1)+'% after stars   ·   fixed lens mass',b)
  }else{
   title('ONE FLASH   /   MODEL ARRIVALS FROM C')
   let x=l+z*.09;
   for(let i=0;i<4;i++){
    let r=d.lens.images[i],v=Y+z*(i-1.5)*.13,h=r[u.model]*sheet30,U=x+h*z/12
    label(l,v+4,r.image,'white',14);line(x,v,l+z,v,'#52749055');line(x,v,U,v,a,2);halo(U,v,a,3);label(U+10,v+5,h.toFixed(2)+' d',a,12)
   }
   label(X,Y-z*.32,u.model+'     /     mass sheet λ = '+sheet30,b,13,'center')
   label(X,Y+z*.33,'Lookback   '+u.lens[0].toFixed(2)+' → '+u.source[0].toFixed(2)+' Gyr',b,13,'center')
   chip(w/2,bottom-14,'Image angles stay fixed',a)
  }
 }else{
  photo(['rim02','rim04','ribbons','south'][sky30]);ruler(sky30===3?.25:10/47.67,sky30===3?'1 arcmin':'10″')
  title(['MIRI   /   o002 · t002','MIRI   /   o004 · t099','NIRCAM   /   F444W + F200W','WFI09   /   F184 • F087 • F062'][sky30])
  chip(w/2,bottom-14,sky30<2?'12.8 µm   ·   repeat 0.993':sky30===2?'15 Dec 2025  ·  GO 8527':'16 Dec 2026  ·  1089',a)
 }
}
