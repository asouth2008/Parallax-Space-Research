// Parallax by Aaron South. Studies 108–113. Only unpack imagery on demand.
let evidence26,plates26;
const data26=()=>evidence26??=load('evidence26'),img26=k=>(plates26??=load('plates26'))[k];
const choice26=[[0,0],[0,0],[0,0],[0,0],[0,0,1],[0,0,1]];
function row26(i,k,items){
 return '<div class=row>'+items.map((s,j)=>button14(s,'choice26['+(i-108)+']['+k+']='+j+';study('+i+')',choice26[i-108][k]===j)).join('')+'</div>'
}
function list26(rs,path){
 const url='https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v26-data/research-data/v26/';
 return '<details class=files24><summary>Trace the evidence · '+rs.length+' inputs</summary><p>Parallax · Aaron South. External records open online. See the same analysis in the extracted v26 folder.</p>'+path.map(k=>'<a href="'+url+k+'" target="_blank" rel="noopener">'+k+'</a>').join(' · ')+
 '<p>UTC times. The archive release field describes the observation. A later product can reuse those exposures.</p>'+rs.map(r=>'<p><a href="'+r.url+'" rel="noopener" target="_blank">'+r.id+'</a><br>'+[r.program,r.detector,r.filter,r.unit].filter(Boolean).join(' · ')+(r.start?'<br>'+r.start+(r.end?' → '+r.end:''):'')+'<br>Created '+(r.created||'—')+' · Release '+(r.release||'—')+'<br>'+[r.context,r.pipeline].filter(Boolean).join(' · ')+'<br><small>SHA-256 · '+r.read+' · '+r.sha256+'</small></p>').join('')+'</details>'
}
function plate26(k,label,x=.5,y=.5,r=0,cls=''){
 let marker='<svg viewBox="0 0 100 100" aria-hidden="true" style="position:absolute;inset:0;width:100%;pointer-events:none"><circle cx="'+x*100+'" cy="'+y*100+'" r="'+(r?100*r:2)+'" fill="none" stroke="#ffd292" stroke-width=".43"/>'+(!r?'<path d="M50 45v3m0 4v3M45 50h3m4 0h3" stroke="#ffd292" stroke-width=".45"/>':'')+'</svg>';
 return '<div class="vframe26 '+cls+'"><img alt="'+label+'" src="'+img26(k)+'">'+marker+'<span>'+label+'</span></div>'
}
function compare26(k,l,k2,l2,split,r=0){
 if(split)return '<div class=pair26>'+plate26(k,l,.5,.5,r)+plate26(k2,l2,.5,.5,r)+'</div>';
 return '<div class=swap26>'+plate26(k,l,.5,.5,r)+'<div id=layer26>'+plate26(k2,l2,.5,.5,r)+'</div></div><label class=mix26>'+l+'<input type=range min=0 max=100 value=50 id=mix26 aria-label="Position of comparison divider" oninput="clip26(this.value)">'+l2+'</label>'
}
function clip26(v){$('layer26').style.clipPath='inset(0 0 0 '+v+'%)'}
function select26(j){
 let p=data26().cy.plates[choice26[0][0]],t=p.marks[j];
 for(let el of document.querySelectorAll('.pin26')){el.style.left=(50-100*t.east/176.11)+'%';el.style.top=(50-100*t.north/176.11)+'%'}
 html('star26',stat('Selected ICRS',t.ra.toFixed(6)+'°, '+t.dec.toFixed(6)+'°')+stat('F213 label · first placement',t.id)+stat('F184 − F213 · first / second',t.first.toFixed(3)+' / '+t.second.toFixed(3)+' mag')+stat('PSF flux · first placement',fmt(t.f184,0)+' / '+fmt(t.f213,0)+' nJy'))
}
function plot26(xs,ys,colors,xlab,ylab,x1,x2,y1,y2,onpick=false){
 let s='<svg viewBox="0 0 540 350" width="100%" id=plot26 role="img" aria-label="'+ylab+' against '+xlab+'"><rect width="540" height="350" rx="10" fill="#06101e"/><g fill="#c9d7ed" font-size="14"><text x="20" y="25">'+ylab+'</text><text x="294" y="338" text-anchor="middle">'+xlab+'</text>';
 for(let i=0;i<=4;i++){
  let x=61+i*111,y=288-i*60;
  s+='<path d="M61 '+y+'H505M'+x+' 48V288" stroke="#20344e"/><text x="'+x+'" y="311" text-anchor="middle">'+(x1+i*(x2-x1)/4).toFixed(1)+'</text><text x="51" y="'+(y+4)+'" text-anchor="end">'+(y1+i*(y2-y1)/4).toFixed(2)+'</text>'
 }
 xs.forEach((x,j)=>{
  let u=(x-x1)/(x2-x1),v=(ys[j]-y1)/(y2-y1);if(u<0||v<0||u>1||v>1)return;
  s+='<circle cx="'+(61+444*u)+'" cy="'+(288-240*v)+'" r="'+(onpick?7:3.45)+'" opacity=".86" fill="'+colors[j]+'" '+(onpick?'style="cursor:pointer" onclick="field26('+j+')"':'')+'><title>'+x.toFixed(3)+' · '+ys[j].toFixed(3)+'</title></circle>'
 })
 return s+'</g></svg>'
}
function field26(j){
 let cy=data26().cy,k=['standard','bright','isolated','tight','clean'][choice26[1][0]],t=cy.tests.filter(r=>r.tag===k)[j];
 $('fld26').value=j;
 html('spot26',stat('Center ICRS',t.ra.toFixed(6)+'°, '+t.dec.toFixed(6)+'°')+stat('Median AB color',fmt(t.color,3)+' mag')+stat('Selected / matched',t.n+' / '+t.paired)+stat('SFD E(B−V)',fmt(cy.tests.filter(r=>r.tag==='standard')[j].ebv,3)+' mag')+'<small style="overflow-wrap:anywhere">'+t.obs+'<br>'+t.second+'</small>')
}
function panels26(i){
 const d=data26(),{cy,ifu,peg}=d,rs=d.products,n=i-108,[a,b,c]=choice26[n],pick=(k,s)=>row26(i,k,s),f=(v,n=2)=>Number(v).toFixed(n),t=stat;
 const title=(a,b)=>'<div class=ey>'+a+'</div><h2>'+b+'</h2>';
 let L='',R='',files=[],paths=['FIGURES.md','README.md','products.csv'],end=()=>{};
 if(i===108){
  const p=cy.plates[a],z=p.field,q=cy.checks.find(v=>v.field===z);
  L=title('Roman · WFI · 18 Dec 2026','Cygnus in two colors')+pick(0,['Eastern field','Western field'])+pick(1,['Composite','Side by side','Slide divider'])+
   (b?compare26(z+'f184','F184',z+'f213','F213',b===1):plate26(z+'color','F184 blue · F213 amber'))+
   '<p>Tap a star to find the closest repeat match. The gold cross marks the field center. North is up and east is left. Masked cores can appear black.</p>';
  R='<h3>One star, two placements</h3><div id=star26></div>'+t('Center ICRS',p.ra+'°, +'+p.dec+'°')+t('Field width','176.11″')+t('Repeated matches',p.marks.length)+t('Median color shift',f(q.median,3)+' mag')+t('Robust scatter',f(q.scatter,3)+' mag')+'<p>PSF measurements from independent dither positions. The camera acquired the two filters at different times. The colors can also reflect a blend or source variability.</p>'+button14('Compare 17 placements','study(109)',true);
  files=rs.filter(r=>r.field==='Roman'&&p.ids.some(k=>[k,k.replace('3019_','4010_').replace('3026_','4003_').replace('f184','f213')].includes(r.obs)));
  paths.push('matches.csv','dust26.py','cyg26.py');
  end=()=>{
   const nearest=(x,y)=>p.marks.reduce((best,r,j)=>{let v=Math.hypot(r.east-x,r.north-y);return v<best.v?{j,v}:best},{v:Infinity}).j;
   document.querySelectorAll('.vframe26').forEach(el=>{
    el.insertAdjacentHTML('beforeend','<i class=pin26></i>');el.style.cursor='crosshair';
    el.onclick=e=>{let q=el.getBoundingClientRect();select26(nearest((.5-(e.clientX-q.left)/q.width)*176.11,(.5-(e.clientY-q.top)/q.height)*176.11))}
   });select26(nearest(0,0))
  }
 }else if(i===109){
  let fit=cy.fits[a],row=cy.tests.filter(q=>q.tag===fit.tag),by=cy.tests.filter(q=>q.tag==='standard');
  L=title('Roman · program 1089','Where the field turns red')+pick(0,['Standard','Brighter','Isolated','Tighter match','No flags'])+pick(1,['Star density','Dust map'])+
   plot26(row.map((q,j)=>b?by[j].ebv:q.density),row.map(q=>q.color),row.map(q=>q.ra>314?'#7edcce':'#ffba7b'),b?'SFD E(B−V) · mag':'F213 sources per square arcminute','Median F184 − F213 · AB mag',b?2:0,b?6:128,-.15,.85,true)+
   '<p>Mint · east &nbsp; Amber · west. Select a point or detector. The apertures overlap.</p><select aria-label="Detector pair" id=fld26 style="max-width:100%" onchange="field26(+this.value)">'+row.map((q,j)=>opt(j,q.obs.slice(16,31))).join('')+'</select><div id=spot26></div>';
  R='<h3>How stable is the relation?</h3>'+t('Density vs color · ρ',f(fit.rho,3))+t('Leave one placement out',f(fit.lo,3)+' to '+f(fit.hi,3))+t('Paired measurements',fit.paired.toLocaleString())+
   '<p>Redder placements have fewer selected F213 sources. Counts include repeated stars. Depth, crowding and stellar populations can change this relation.</p>'+t('SFD vs color · standard',f(cy.groups[0].dustColor,3))+t('Eastern group only',f(cy.groups[1].dustColor,3))+'<p>The coarse infrared dust map traces the full column. It gives weaker agreement when the western fields are included. It cannot assign a distance or extinction to one star.</p>'+button14('Inspect the images','study(108)');
  files=rs.filter(v=>v.field==='Dust'||v.id.endsWith('.parquet'));paths.push('placements.csv','dust26.py','map26.py');end=()=>field26(0)
 }else if(i===110){
  let v=peg.cross[0],h=peg.reg.find(r=>r.k==='f814w'&&r.shift===0);
  L=title('Local Group · Pegasus W','The same sky, three programs')+pick(0,['Hubble / Webb','Webb F277W'])+pick(1,['Side by side','Slide divider'])+
    (a?compare26('oldL','7196 · F277W','newL','7119 · F277W',!b,.25):compare26('hst','ACS · 2022','short','NIRCam · 2025',!b,.25))+'<p>ICRS 358.312428°, +22.102411° · 120″ wide. Ring radius 30″. Detector gaps are black. Independent display stretches prevent direct brightness comparisons.</p>';
  R='<h3>Check the registration</h3>'+t('F814W peaks near F090W',h.hit+' / '+h.n)+t('Median separation',f(h.med,3)+'″')+t('F277W · 7196 to 7119',v.n+' / '+v.available)+t('Opposite 2″ shifts','0 and 0')+t('7119 − 7196 median',f(v.median,3)+' mag')+t('Robust scatter',f(v.mad,3)+' mag')+'<p>GO 7119 covered the center in November 2025. GO 7196 began three days later. The different mosaics and selection functions matter for source counts.</p>'+button14('Compare center and annulus','study(111)',true)+button14('Locate Pegasus W',"jump18('Pegasus W')")+button14('Open v25 counts','study(105)');
  files=rs.filter(r=>r.field==='Pegasus');paths.push('peg26.py','depth.csv')
 }else if(i===111){
  let tag=['compact0.09','all0.09','bright','faint'][a],g=peg.rows.find(r=>r.tag===tag);
  let pts=peg.pairs.filter(q=>(a===1||q.compact)&&(a!==2||q.m<24.5)&&(a!==3||q.m>=24.5)&&(b===0||(b===1?q.r<30:q.r>=30)));
  L=title('Pegasus W · GO 7119','The color–magnitude diagram')+pick(0,['Compact','All','F090W < 24.5','Fainter'])+pick(1,['Both','Center','Annulus'])+
   plot26(pts.map(q=>q.m-q.n),pts.map(q=>q.m),pts.map(q=>q.r<30?'#76e7d6':'#ffb46f'),'F090W − F150W · AB mag','F090W · AB mag',-1,3,30,18)+
   '<p>Mint · radius below 30″ &nbsp; Amber · 30–60″. The selected set has '+pts.length+' matches. The display clips extreme colors. Counts include the full selection.</p>';
  R='<h3>Correct for the gaps</h3>'+t('Center / outer count',g.inner+' / '+g.outer)+t('Usable area · arcsec²',f(peg.inside,0)+' / '+f(peg.outside,0))+t('Area ratio',f(g.alpha,3))+t('Excess · counting error',f(g.excess,1)+' ± '+f(g.sigma,1))+t('Projected radius at 915 kpc','133 pc')+'<p>Compact means F090W has no extended-source tag. The central excess survives a narrower match. The control annulus could include galaxy members.</p>'+t('F090W blank scatter · nJy',peg.depth.slice(0,2).map(q=>f(q.mad)).join(' / '))+t('F150W blank scatter · nJy',peg.depth.slice(2,4).map(q=>f(q.mad)).join(' / '))+'<p>These are 0.12″ blank-aperture noise estimates. Membership, completeness and stellar ages remain open.</p>'+button14('See the footprint','study(110)');
  files=rs.filter(r=>r.program===7119);paths.push('cmd.csv','depth.csv','peg26.py')
 }else{
  let comet=i===112,u=ifu,keys=comet?['atlas','nod']:['pablo','rawsky','sky0','sky1'],k=keys[a],v=u.records[k][2*c+b],m=u.maps[k],g=u.geo;
  L=title(comet?'Solar System · NIRSpec IFU':'Deep sky · MIRI MRS',comet?'3I/ATLAS at 13 AU':'Pablo’s Galaxy')+pick(0,comet?['Comet','Sky nod']:['Combined','Science','Sky A','Sky B'])+pick(1,comet?['CO₂','CO']:['8.586 µm','Stellar redshift'])+
   '<div class=cube26>'+plate26(k,'Aperture · '+f(v.r,3)+'″',m.x,m.y,v.r/m.side)+'<div>'+t('ICRS · target',comet?'106.728608°, +19.272982°':'53.165310°, −27.814139°')+t('Center · µm',f(v.center,5))+t('Half-width · µm',f(v.half,4))+'<small>Gold circle on a continuum image. Sky positions sample a separate field.</small></div></div>'+
   chart25(u.spectra[k+['.small','','.large'][c]],'µJy at '+f(v.r,3)+'″ · wavelength (µm)',false,v.center)+
   '<p>'+(comet?'November 5 · 001 is already sky-subtracted. 002 is a background control.':'GO 8213 · The two target products share exposures. Both sky patches come from observation 002.')+'</p>';
  R='<h3>Change extraction radius</h3>'+pick(2,comet?['0.20″','0.30″','0.40″']:['0.255″','0.340″','0.425″'])+t('Band integral',f(v.signal,3))+t('Spatial / spectral scatter',f(v.spMAD,3)+' / '+f(v.waveMAD,3))+t('Offsets as extreme',v.spTail+' / '+v.spN)+t('Other windows as extreme',v.waveTail+' / '+v.waveN)+'<small>Units of 10⁻¹⁷ erg s⁻¹ cm⁻². Overlapping controls are correlated.</small>';
  if(comet){
   R+='<p>The nod residual competes with the on-target signal in both windows. These apertures yield no secure gas detection or production rate.</p>'+t('JWST range',f(g['@-170'].obs,5)+' AU')+t('Light time',f(g.light/60,2)+' min')+t('Earth vs Webb direction',f(g.sep,2)+'″')+t('Aperture radius',f(v.r*g.kmPerArc,0)+' km')+button14('Open track at emission','which21=2;at21='+String(g.jd-g.light/86400)+';zoom21=0;openField(76)',true);
   files=rs.filter(r=>r.program===13145||r.field==='Geometry');paths.push('orbit26.py')
  }else{
   R+=t('Half-width · 0.0039 µm',f(g.trials[0].trials[0],2)+' · combined, 0.34″')+'<p>The proposal window spans two peaks. Its integral changes sign in a narrower wavelength window. Both sky patches show structure near 8.59 µm. A molecular line remains unconfirmed.</p>'+t('Stellar redshift','3.064 ± 0.002')+t('Predicted H₂ · 1–0 S(1)',f(2.121833*4.064,5)+' µm')+t('Planck18 age',f(g.age,3)+' Gyr')+button14('Locate Pablo’s Galaxy',"jump18('Pablo’s Galaxy')",true)
   files=rs.filter(r=>r.program===8213)
  }
  paths.push('ifu26.py','apertures.csv','extractions.npz')
 }
 tab(L,R+list26(files,paths)+'<div class=row>'+labs.slice(108,114).map((k,j)=>button14(k,'study('+(j+108)+')',j===n)).join('')+'</div>');
 end()
}
