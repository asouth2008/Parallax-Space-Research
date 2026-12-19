// Parallax by Aaron South. Analysis and image payloads decode on demand.
let evidence24,plates24;
const data24=()=>evidence24??=load('evidence24'),plate24=k=>(plates24??=load('plates24'))[k];
const selections24=[0,0,0,0,0,0,0,0],radii24=[1,1,1,0,1,0,0,0];
function select24(i,labels,rs=false){
 const k=(rs?'radii':'selections')+'24['+(i-94)+']';
 return '<div class=row>'+labels.map((s,n)=>button14(s,k+'='+n+';study('+i+')',(rs?radii24:selections24)[i-94]===n)).join('')+'</div>'
}
function record24(field){
 const list=data24().products.filter(p=>p.field===field);
 return '<details class=files24><summary>Products & timing · '+list.length+'</summary><p>UTC · CAOM public-release field when indexed. File dates and product creation can differ.</p>'+list.map(p=>'<p><b>'+p.instrument+' · '+p.program+' · '+p.band+'</b><br><a href="'+p.url+'" target="_blank" rel="noopener">'+p.id+'</a><br>Acquired '+p.start+' to '+p.end+'<br>Created '+p.created+'<br>Release '+(p.release||'unverified')+'<br>'+p.pipeline+' · '+p.context+'</p>').join('')+'</details>'
}
function pulsePlot24(q,t,k){
 let xs=i=>45+t[i].minutes*1.3,ys=v=>117-3000*(v-1);
 let svg='<svg viewBox="0 0 640 230" role="img" aria-label="Measured relative flux against minutes since first exposure"><rect width="640" height="230" rx="14" fill="#071223"/><rect x="'+(xs(23)-3)+'" y="23" width="39" height="184" fill="#f8bc6f20"/>';
 for(let f of [0.98,1,1.02])svg+='<path d="M44 '+ys(f)+' H620" stroke="#324862"/><text x="5" y="'+(ys(f)+4)+'" fill="#bdd3ed">'+f.toFixed(2)+'</text>';
 let a=[q.curve,q.aper02_flux,q.aper04_flux][k];
 a.forEach((v,j)=>{if(v!=null)svg+='<circle cx="'+xs(j)+'" cy="'+ys(v)+'" r="3.5" fill="'+(t[j].injected?'#ffc379':'#83e8dc')+'"><title>'+t[j].start+' · '+v.toFixed(5)+'</title></circle>'});
 return svg+'<g fill="#c5d6e7"><text x="46" y="222">10:20 UTC</text><text x="268" y="222">18 DEC 2026</text><text x="544" y="222">17:36 UTC</text></g></svg>'
}
function panels24(i){
 let d=data24(),n=i-94,a=selections24[n],b=radii24[n],s=d.series,q=s.outlier,
 f=['Bridge','Pair','Core','Pulse','Polar','Spiral','Standard','Window'][n],m=d.images[f],sky=d.sky.find(v=>v.idx===i);
 const title=['One galaxy, two sides','How far apart are the bright peaks?','The missing center of R136','A dip on one detector','A rise across four filters','The field beside the target','The same star, different filters','Which photons are new?'][n],
 sub=['Roman · NGC 5195 · 16 Dec','Roman · The Antennae · 16 Dec','Roman · 30 Doradus · 16 Dec','Roman · F129 · 18 Dec','Webb · J0146+4914 · 12 Dec 2025','Webb · M74 · 18 Dec 2025','Roman & Webb · C26202','MAST · 12–19 Dec 2026'][n];
 let L='<div class=ey>'+sub+'</div><h2>'+title+'</h2>',R='',D='',map='';
 if(m){
  const names=m.keys.map(k=>d.grids[k].band),g=d.grids[m.keys[0]],width=g.grid*g.step,
   one=a?m.keys[a-1]:f,two=m.keys[f==='Polar'?3:1]||m.keys[0],scale=100/width;
  let marks='';
  if(i===95){
   let p=m.peaks[b*3+Math.max(0,a-1)],v=p.peaks.map(r=>[50-r[0]*scale,50-r[1]*scale]);
   marks='<line x1="'+v[0][0]+'" y1="'+v[0][1]+'" x2="'+v[1][0]+'" y2="'+v[1][1]+'" stroke-dasharray="1 1"/>'+v.map(([x,y])=>'<circle cx="'+x+'" cy="'+y+'" r="2.5"/>').join('')
  }else if(i===94||i===96){
   let r=[10,20,40][b]*scale,u=[20,40,55][b]*scale;
   for(let side of [1,-1]){
    let pt=(radius,sign)=>[50+side*radius*.707107,50+sign*radius*.707107].join(' ');
    marks+='<path d="M'+pt(r,-1)+' L'+pt(u,-1)+' A'+u+' '+u+' 0 0 '+(side>0?1:0)+' '+pt(u,1)+' L'+pt(r,1)+' A'+r+' '+r+' 0 0 '+(side>0?0:1)+' '+pt(r,-1)+'Z"/>'
   }
  }else if(i===98||i===100)marks='<circle cx="50" cy="50" r="'+([1,1.5,2][b]*scale)+'"/>';
  L+=select24(i,(i===100?['F213']:['Color',...names]))+'<div class=plate24><img alt="'+sub+' aligned cutout" src="'+plate24(one)+'"><img alt="" id=back24 style="opacity:0" src="'+plate24(two)+'"><svg viewBox="0 0 100 100"><g fill="none" stroke="#ffe0a1" stroke-width=".34">'+marks+'</g><path stroke="white" stroke-width=".6" d="M5 94h20"/><text x="5" y="91" fill="white" font-size="3">'+fmt(width/5,1)+'″</text></svg></div>';
  if(i!==100)L+='<label class=blend24>Blend toward '+d.grids[two].band+'<input type="range" id=mix24 value=0 min=0 max=100 oninput="$(\'back24\').style.opacity=this.value/100"></label>';
  L+='<p>ICRS '+g.center.map(v=>v.toFixed(6)+'°').join(' · ')+'<br>North up · east left · '+fmt(width,1)+'″ across</p><small>'+(i===100?'Single-band stretch.':'Blue → green → red · '+names.slice(0,3).join(' / ')+'.')+' Independent stretches. Dark holes can be missing pixels.</small>';
  if(sky)map=button14('Locate '+sky.name,"jump18('"+sky.name+"')",true);
 }
 if(i===94||i===96){
  R='<h3>East / west · paired sectors</h3>'+select24(i,['10–20″','20–40″','40–55″'],true);
  let rows=m.sides.filter(r=>r.lo===[10,20,40][b]),half=rows.length/2;
  rows.slice(0,half).forEach((r,j)=>R+=bar23(d.grids[r.id].band+' · 0.6″ smoothing',r.ratio,1.3,'',3)+stat('At 1.5″',fmt(rows[j+half].ratio,3)));
  R+='<p>Each ratio compares medians over opposite areas at the same radius. A value below one means the east side is fainter.</p>';
  if(i===94)R+='<h3>The reversal is local</h3><p>At 20–40″ the eastern lane is fainter at F062 in all six slices. F158 and F213 reverse that sign. Program 1028 adds a separate F146 exposure with a smaller positive contrast. Inside 20″ both sides of the color comparison favor the west.</p><p>Dust and a different mix of stars could both contribute. The 8.58 Mpc M51 distance puts the middle annulus at 0.83–1.66 kpc in projection.</p>';
  else R+='<h3>Usable area within 2″</h3>'+m.rings.filter(r=>r.lo===0).map(r=>stat(d.grids[r.id].band,fmt(r.valid*100,1)+'%')).join('')+'<p>The central half parsec has too little usable area for a total-light comparison. At 20–40″ the east is faint in every band. Bright nebulosity, stars and obscuration all matter. A strong background subtraction can erase the signal at the outer edge.</p>';
 }else if(i===95){
  let p=m.peaks[b*3+Math.max(0,a-1)];
  R='<h3>Change the smoothing scale</h3>'+select24(i,['σ 0.5″','σ 1″','σ 2″'],true)+stat('Peak finder',d.grids[p.id].band)+stat('Separation',fmt(p.sep,2)+'″')+stat('Projected at 22 ± 3 Mpc',fmt(p.kpc,2)+' ± '+fmt(p.kpc*3/22,2)+' kpc')+'<p>Find the brightest smoothed sample in each 9″ search circle. Color mode uses F062 for the markers. The two circles mark brightness peaks, which can move with the dust lanes and smoothing scale.</p>'+p.peaks.map((r,j)=>stat(j?'South':'North',r.slice(2,4).map(v=>v.toFixed(6)+'°').join(' / '))).join('')+'<p>The nine trials span 66.74–68.05″. The assumed distance dominates the conversion to kiloparsecs. The separation along the line of sight is unknown.</p>'
 }else if(i===97){
  L+=select24(i,['PSF','Aper 02','Aper 04'])+pulsePlot24(q,s.track,a)+stat('Window vs rest',fmt(100*[q.depth,q.aper02_fluxDepth,q.aper04_fluxDepth][a],2)+'%')+'<p>ICRS 136.353804° · −70.065093°<br>41 F129 exposures to WFI01 · first label 957. Orange marks a fixed window. Blank spans have no measurements in this sample.</p><img style="width:100%" src="'+plate24('Warm')+'" alt="Three Roman detector cutouts with warm pixels in orange"><p>Frames 41, 54 and 64 · native detector orientation. Orange marks warm pixels. The nearest is 3.09 pixels away.</p>';
  R='<h3>Candidate · one pointing</h3><p>Frame 54 is 3.46% below the mean of 41 and 64 in a four-pixel aperture after excluding warm pixels. Thirty nearby catalog controls give −0.19% median contrast and 0.75% robust scatter. The frames were selected after inspecting the curve.</p><p>The PSF and apertures share photons. A fixed detector pattern, blend or stellar modulation remain possible. Repeat with a different detector placement.</p><h3>Inject a 3% dip</h3><p>Count curves crossing 2% in exposures 51–56. Compare with the same curves unmodified.</p>'+s.bins.map((v,j)=>stat(['S/N 25–60','60–150','150+'][j],v.recovered+'/'+v.n+' · '+v.null+' unmodified')).join('')+'<p>Catalog-level sensitivity, conditional on repeat detections. The 132-minute gap limits timing.</p>';
 }else if(i===98||i===100){
  let rows=m.phot.filter(r=>r.r===[1,1.5,2][b]&&r.b===3);
  R='<h3>Aperture radius</h3>'+select24(i,['1″','1.5″','2″'],true)+rows.map(r=>bar23(d.grids[r.id].band,r.mJy*1000,i===98?180:670,' µJy',1)+stat('Blank scatter',fmt(r.blankMAD*1000,2)+' µJy')).join('');
  if(i===98)R+=stat('18 / 7.7 µm flux density',fmt(rows[3].mJy/rows[0].mJy,2))+'<p>The source rises toward 18 µm. A steady Rayleigh–Jeans tail predicts about 0.18. The filters were observed in sequence over 0.64 of a reported 2.057 h cycle. Orbital changes, aperture losses and additional emission can alter the slope.</p>'+stat('Gaia DR3 · inverse parallax','56.68 ± 0.26 pc')+'<p>Blank scatter excludes calibration and aperture corrections. The offset glow east of the star lies beyond the source aperture.</p>';
  else R+='<h3>Two different comparisons</h3>'+s.standard.map((r,j)=>stat('F213 PSF · '+(j+1),fmt(r.psf_flux/1000,1)+' µJy')).join('')+'<p>Webb F210M measured 627.7 µJy in a 1″ aperture on December 13. Roman F213 measured 581.1 µJy on December 15 in the same nominal radius. The Roman conversion uncertainty alone is 5.9%. Bandpass and enclosed light differ.</p>'+button14('See Webb subarrays','study(90)');
 }else if(i===99){
  R='<h3>Which features line up?</h3>'+select24(i,['σ 0.5″','σ 1″'],true);
  let rows=m.ranks.filter(r=>r.sigma===[.5,1][b]);for(let j=0;j<9;j+=3)R+=stat(rows[j].bands.join(' / '),fmt(rows[j+1].rho,3))+stat('Shifted ±11″',fmt(rows[j].rho,3)+' / '+fmt(rows[j+2].rho,3));
  R+='<p>Spearman rank correlations use the common valid grid. Long-wave filaments line up better at zero offset. Samples share structure, so these coefficients describe the image without a formal detection probability.</p><h3>Coverage limit</h3><p>The named target lies 89.38″ from this center. Its detector x is about 1182 in a 1032-column image. These are adjacent MIRI images released December 19, 2026.</p>';
 }else{
  L+=stat('Roman CAOM records','9,536')+stat('Exposure prefixes · includes darks','545')+stat('WFI01 image file dates','2,015')+stat('Acquired inside window','1,561')+stat('Matched CAOM releases','505')+'<p>Program · files / acquired / release match</p>'+d.survey.map(r=>stat(r.program+' · '+r.bands.join(' '),r.n+' / '+r.new+' / '+r.release)).join('');
  R='<h3>Separate the clocks</h3><p>The returned Roman release timestamps run from '+d.archive.first+' to '+d.archive.last+' UTC. The WFI01 search is a separate detector sample. Twenty-eight IDs overlap the earlier 500-row inventory. The 454 older exposures include October calibration data and December 2–8 observations.</p><h3>The Brick and B 452</h3><p>The same 61 file sets as v23 include 30 detector records, none acquired after October 20. A skycell alone cannot supply a repeat epoch.</p>'+button14('The Brick','study(78)')+button14('Crowded light','study(77)')+'<h3>Wide survey · 1400</h3><p>Three F158 catalogs from December 17 shift on the sky. Just 40 then zero eligible pairs match the first catalog within 0.09″. Consecutive file numbers cannot guarantee repeat coverage.</p>'+record24('Wide')
 }
 D='<div class=line></div><div class=row>'+map+button14('Release inventory','study(101)')+'</div>'+(i===101?'':record24(f))+'<p class="muted">Parallax · Aaron South · v24<br>'+([98,99].includes(i)?'Webb · NASA / ESA / CSA · STScI':'Roman · NASA / STScI / Caltech-IPAC')+' · MAST</p>';
 tab(L,R+D+'<div class=row>'+Array.from({length:8},(_,j)=>button14(labs[94+j],'study('+(94+j)+')',n===j)).join('')+'</div>')
}
