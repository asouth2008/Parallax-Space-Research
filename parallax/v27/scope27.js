// Parallax by Aaron South · Six new studies from the v27 evidence ledger.
let evidence27,plates27;
const data27=()=>evidence27??=load('evidence27'),img27=k=>(plates27??=load('plates27'))[k];
const state27=[[0,0,0],[0,1,0],[0,1,7],[3,1,1],[7,0,0],[0,1,0,0]];
function row27(i,k,items){
 return '<div class=row>'+items.map((s,j)=>button14(s,'state27['+(i-114)+']['+k+']='+j+';study('+i+')',state27[i-114][k]===j)).join('')+'</div>'
}
function trace27(files,paths){
 const url='https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v27-data/research-data/v27/';
 return '<details class=files24><summary>Trace the evidence · '+files.length+' inputs</summary><p>Parallax · Aaron South. Files are also in the research ZIP. Web links need a connection.</p>'+
 ['FIGURES.md',...paths,'README.md','products.csv','REBUILD.md'].map(k=>'<a href="'+url+k+'" target="_blank" rel="noopener">'+k+'</a>').join(' · ')+
 '<p>Acquired → file created → archive release field. These dates can refer to different stages. The table hashes refer to the December 19 snapshot.</p>'+files.map(r=>'<p><a target="_blank" rel="noopener" href="'+r.url.replaceAll('&','&amp;')+'">'+r.id+'</a><br>'+[r.program,r.detector,r.filter,r.unit].filter(Boolean).join(' · ')+(r.start?'<br>'+r.start+' to '+r.end+'<br>Created '+r.created+' · Release '+r.release:'')+'<br><small>'+r.read+' · SHA-256 '+r.sha256+'</small></p>').join('')+'</details>'
}
function svg27(series,label,xlabel,guide){
 const X=series.flat().map(r=>r[0]),Y=series.flat().map(r=>r[1]),l=Math.min(...X),r=Math.max(...X),lo=Math.min(...Y),hi=Math.max(...Y);
 const x=v=>68+493*(v-l)/(r-l||1),y=v=>204-151*(v-lo)/(hi-lo||1),f=v=>+v.toPrecision(4);
 let s='<svg role="img" aria-label="'+label+'" viewBox="0 0 590 270" width="100%"><rect width="590" height="270" fill="#081427" rx="16"/><g font-size="16" fill="#c2d9e9"><text x="22" y="30">'+label+'</text>';
 for(let a of [lo,(lo+hi)/2,hi])s+='<path d="M65 '+y(a)+'H565" stroke="#30415c"/><text text-anchor="end" x="59" y="'+(y(a)+5)+'">'+f(a)+'</text>';
 for(let a of [l,(l+r)/2,r])s+='<text text-anchor="middle" x="'+x(a)+'" y="229">'+f(a)+'</text>';
 if(guide!=null)s+='<path d="M'+x(guide)+' 42V211" stroke="#f5d286" stroke-width="2" stroke-dasharray="6 4"/>';
 series.forEach((a,j)=>{
  let c=['#7ae2d3','#ffbc80','#8dacf5'][j];
  s+='<polyline fill="none" stroke="'+c+'" stroke-width="2.5" points="'+a.map(([u,v])=>x(u)+','+y(v)).join(' ')+'"/>';
  if(a.length<30)s+=a.map(([u,v])=>'<circle r="4.5" fill="'+c+'" cx="'+x(u)+'" cy="'+y(v)+'"><title>'+f(u)+' · '+f(v)+'</title></circle>').join('')
 });
 return s+'<text x="300" text-anchor="middle" y="256">'+xlabel+'</text></g></svg>'
}
function map27(g,mode){
 let p=Object.values(g.outlines).flat(),xx=p.map(r=>r[0]),yy=p.map(r=>r[1]),x0=Math.max(...xx),y0=Math.max(...yy);
 let k=560/(x0-Math.min(...xx)),h=(y0-Math.min(...yy))*k+72;
 const x=v=>20+(x0-v)*k,y=v=>22+(y0-v)*k,n=a=>a.toFixed(2);
 let s='<svg viewBox="0 0 600 '+h+'" id=map27 width="100%" style="cursor:crosshair;touch-action:pan-y" aria-label="Roman coverage with Gaia stars, north up"><rect width="600" height="'+h+'" rx="12" fill="#081525"/>';
 if(mode!==2)for(let [id,u,v,a,count,c] of g.cells){
  if(a<3420)continue;
  let w=mode===0?(c+.04)/.55:count/a*8;
  s+='<rect x="'+x(u+59)+'" y="'+y(v+59)+'" width="'+118*k+'" height="'+118*k+'" fill="'+(mode===0?'#fa9148':'#57bfce')+'" opacity="'+Math.min(.95,Math.max(.06,w))+'"><title>'+id+' · '+count+' stars · '+c+' mag</title></rect>'
 }
 for(let [name,poly] of Object.entries(g.outlines))s+='<polygon points="'+poly.map(([u,v])=>x(u)+','+y(v)).join(' ')+'" stroke="#8bc2ed" stroke-opacity=".72" fill="none" stroke-width="1.2"><title>'+name+'</title></polygon>';
 if(mode===2)s+='<path stroke="#92c3fa" stroke-width="1.6" d="'+g.positions.map(([u,v])=>'M'+n(x(u))+' '+n(y(v))+'h.8').join('')+'"/>';
 const points=g.stars.map(t=>[x((t[1]-g.ra)*3600*Math.cos(g.dec*Math.PI/180)),y((t[2]-g.dec)*3600)]);
 points.forEach(([u,v],j)=>{let t=g.stars[j];s+='<circle r="'+(t[9]?4:2.8)+'" cx="'+u+'" cy="'+v+'" fill="'+(t[9]?'#fe84bb':t[3]<650?'#9af4dc':t[3]<950?'#ffe692':'#fff')+'" stroke="#061124" stroke-width=".6"/>'});
 s+='<circle id=pin27 r="9" fill="none" stroke="#fcdb87" stroke-width="2"/><path d="M28 '+(h-22)+'h'+(k*120)+'" stroke="#eef8ff" stroke-width="3"/><text fill="#eef8ff" x="'+(40+k*120)+'" y="'+(h-16)+'" font-size="16">2′</text><text fill="#b7cede" x="568" y="'+(h-16)+'" text-anchor="end" font-size="16">N ↑  E ←</text></svg>';
 return [s,()=>{
  let svg=$('map27');
  function select(j){
   let t=g.stars[j],q=$('pin27');q.setAttribute('cx',points[j][0]);q.setAttribute('cy',points[j][1]);$('xp27').value=j;
   html('read27',stat('ICRS · J2016.0',t[1].toFixed(6)+'°, +'+t[2].toFixed(6)+'°')+stat('Geometric distance',Math.round(t[3])+' pc · '+Math.round(t[4])+'–'+Math.round(t[5]))+stat('XP extinction',t[6].toFixed(3)+' ± '+t[7].toFixed(3))+stat('F213 match',t[10]===-1?'None within 0.15″':t[11].slice(16,31)+' #'+t[12])+stat('Raw flags',t[10]===-1?'—':t[10]+(t[10]&2?' · saturation bit':''))+(t[9]?'<p>Near a listed Kuhn member or candidate.</p>':''))
  }
  svg.onclick=e=>{let t=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse()),ds=points.map(([u,v])=>Math.hypot(u-t.x,v-t.y));select(ds.indexOf(Math.min(...ds)))};
  $('xp27').onchange=e=>select(+e.target.value);select(0)
 }]
}
function panels27(i){
 const d=data27(),[a,b,c,e]=state27[i-114],t=stat,f=(x,n=2)=>Number(x).toFixed(n),pick=(k,v)=>row27(i,k,v);
 const head=(u,v)=>'<div class=ey>'+u+'</div><h2>'+v+'</h2>';
 let L='',R='',end=()=>{},paths=[],group='';
 if(i===114||i===115){
  group='Roman';paths=['stars.csv','cells.csv','slices.csv','pairing.csv','registered.csv','iphas.csv','cyg27.py','inventory27'];
  const g=d.cyg[a?'W':'E'],field=pick(0,['East','West']),u=g.audit;
  if(i===114){
   let [svg,init]=map27(g,b);end=init;
   L=head('Roman WFI + Gaia DR3','Dust at different distances')+field+pick(1,['Redder cells','Source density','Optical matches'])+svg+
   '<p>Tap the map or choose a Gaia XP star. Mint lies within 650 pc, gold at 650–950 pc, white beyond. Pink flags published young-star positions. Blue outlines trace the F184 detectors. The two-band mask assigns each location once.</p><select id=xp27 aria-label="Gaia source" style="max-width:100%">'+g.stars.map((v,j)=>opt(j,v[0])).join('')+'</select><div id=read27></div>';
   let bins=g.slices.filter(r=>r.mode===['all','omit','tight','median'][c]),p=g.pairs.find(v=>v.mode===(c===1?'omit':c===2?'conf':'TgG')&&v.a===0&&v.b===1);
   R='<h3>'+g.xp+' optical probes · '+(a?'west':'east')+'</h3>'+pick(2,['Distance bounds','Omit young','High confidence','Median only'])+bins.map(v=>t(v.lo+'–'+v.hi+' pc · '+v.n+' stars',f(v.dust,3)+(v.ci.length?' ['+v.ci.join(' – ')+']':''))).join('')+
    '<p>Median XP extinction parameter with 16–84% cell bootstrap intervals. Bounds keep the reported distance interval inside each bin. High confidence also cuts on extinction error.</p>'+
    t('≥95% covered · 2′ cells',g.full)+t('Color vs density · ρ',g.rank)+t('Bright selection · ρ',g.bright)+
    (p?t('Matched near − foreground',f(p.delta,3)+' · '+p.n+' pairs'):'')+
    '<p>Separate pair check uses bounded distances and similar temperature, gravity and G. The high-confidence pair check uses the temperature flag. Optical and infrared samples trace the same sky with very different selection.</p>'+button14('Audit the matches','study(115)',true)+button14('View Roman pixels','study(108)')
  }else{
   let rows=g.frac.slice(b*3,b*3+3);
   L=head('Cygnus · optical selection','Who disappears?')+field+pick(1,['12–17','17–19','19–20','20–21.5'])+
   '<p>Gaia counterparts among clean F213 sources by F184 − F213 color, in the selected F213 AB range.</p>'+rows.map((r,j)=>t(['Below 0.2','0.2 to 0.4','Above 0.4'][j],r[5]+' / '+r[4]+' · '+f(100*r[5]/r[4],2)+'%')).join('')+
   svg27([0,1,2].map(j=>g.frac.filter((r,i)=>i%3===j).map(v=>[(v[0]+v[1])/2,100*v[5]/v[4]])),'Match fraction (%) · mint / amber / blue','F213 AB bin center')+'<p>Curves follow the color bins above. Near-zero curves overlap. Counterparts within 0.15″ must be reciprocal.</p>';
   R='<h3>Moving Gaia to December 2026</h3>'+g.match.map((v,j)=>t(['Propagated','Fixed at 2016','Shift −2″','Shift +2″'][j],v[2]+' matches')).join('')+
   t('Median separation',g.match[0][4]+'″')+t('Raw F213 / XP',u[0]+' / '+g.xp)+t('Saturation bit set',u[2])+t('Clean two-band XP','0')+'<p>Raw matches show why an optical extinction curve cannot be read directly from the clean infrared stars. The nearest stars are often flagged as saturated. Faint red infrared sources rarely have optical matches.</p>'+button14('Map the stars','study(114)',true)
  }
 }
 if(i===116){
  group='Pegasus';paths=['recovery.csv','trials.npz','inject27.py'];
  const u=d.injection,z=u.rows.filter(r=>r[0]===[0,.6][a]&&r[2]===(a?5:[4,5,6][b])),v=z[c];
  const rate=q=>100*q[3]/q[0],sigma=q=>Math.sqrt(rate(q)*(100-rate(q))/q[0]);
  L=head('Pegasus W · Webb GO 7119','Recover injected stars')+pick(0,['Equal AB','Red +0.6'])+
  (a?'<p>Red trials use the 5σ selection.</p>':pick(1,['4σ','5σ','6σ']))+
  svg27([3,4].map(i=>z.map(q=>[q[1],rate(q[i])])),'Recovered in both filters (%)','Injected F090W · AB',v[1])+
  '<p>Mint · inner 30″ &nbsp; Amber · 30–60″. Select a magnitude. Each point uses the same 800 trial positions per region.</p>'+pick(2,z.map(r=>String(r[1])));
  R='<h3>Detection at AB '+v[1]+'</h3>'+[3,4].map((j,k)=>t(k?'Outer':'Inner',v[j][3]+' / 800 · '+f(rate(v[j]),1)+'%')).join('')+
   t('Inner − outer · points',f(rate(v[3])-rate(v[4]),1)+' ± '+f(Math.hypot(sigma(v[3]),sigma(v[4])),1))+
   t('5σ blank hits / 800','3 and 1')+t('Empirical PSF inputs','61 and 71')+
   '<p>358.312428°, +22.102411°. Synthetic point sources on real F090W and F150W backgrounds. A positional peak test with counting errors cannot establish official catalog completeness. Stellar profiles, noise correlations and masks matter.</p>'+button14('See the observed CMD','study(111)',true)+button14('View the field','study(110)')
 }
 if(i===117){
  group='MIRI';paths=['photometry.csv','miri.npz','miri27.py','star27.py'];
  let z=d.miri,h=z.bands[a],v=h.tests[c],r=z.bands[0].tests[c];
  const tile=q=>'<div class=vframe26><img alt="MIRI '+q.wave+' microns" src="'+img27((b?'m':'n')+q.wave)+'"><svg viewBox="0 0 100 100" style="position:absolute;inset:0;width:100%;pointer-events:none"><circle cx="50" cy="50" r="'+100*v.radius/9.68+'" fill="none" stroke="#ffd493" stroke-width=".48"/></svg><span>'+q.wave+' µm</span></div>';
  L=head('Webb · MIRI · 12 Dec 2025','An infrared rise')+pick(0,['7.7 µm','12.8 µm','15 µm','18 µm'])+pick(1,['Native','Matched width'])+
   '<div class=pair26>'+tile(z.bands[0])+tile(h)+'</div><p>F770W at left. The ring follows the aperture at the propagated Gaia position. Each crop is 9.68″ across, north up, east left, with its own stretch. Matched width approximates 0.85″.</p>'+
   svg27([z.bands.map(q=>[q.wave,q.tests[c].flux]),z.bands.map(q=>[q.wave,r.flux*(7.7/q.wave)**2])],'Flux density · µJy','Wavelength · µm',h.wave);
  R='<h3>ATO J026.6489+49.2452</h3>'+pick(2,['0.8″','1.2″','1.6″'])+t('Gaia position at visit','26.648938°, +49.245240°')+t('Distance',z.d+' pc · '+z.lo+'–'+z.hi)+
   t('Native aperture · µJy',f(v.flux)+' ± '+f(v.noise))+t('Recentered · µJy',f(v.recenter))+t('Wider sky · µJy',f(v.alt))+t('Matched 1.2″ · µJy',h.matched)+t('Above reference',f(v.flux/(r.flux*(7.7/h.wave)**2))+'×')+
   '<p>Mint shows aperture flux. Amber extrapolates a Rayleigh–Jeans slope from 7.7 µm. Errors use 64 blank apertures and omit absolute calibration. The four filters were observed in sequence. Source variability could affect the slope.</p>'+button14('Locate ATO', "jump18('ATO J026.6489+49.2452')",true)
 }
 if(i===118){
  group='TESS';paths=['events.csv','control.csv','clock27.py','tess27.py'];
  let z=d.clock,v=z.rows[a];
  L=head('TESS · TIC 402026209','WASP-4 b on the clock')+pick(0,z.rows.map(q=>'S'+q.sector))+pick(1,['Folded flux','Timing residuals'])+
   (b?svg27([z.rows.map(q=>[q.sector,q.sec]),z.rows.map(q=>[q.sector,q.pred])],'Offset from reference · seconds','Sector number',v.sector):svg27([v.fold],'Relative flux change (%)','Seconds from reference center',0))+
   '<p>'+(b?'Mint shows sector medians. Amber extrapolates the linear fit through S69. Both are relative to the same reference clock.':'Five-minute bins relative to the published linear clock. Only complete windows with clean cadences enter.')+'</p>';
  R='<h3>Sector '+v.sector+' · '+v.n+' events</h3>'+t('Median depth',f(v.depth,3)+'%')+t('Off-phase depth',f(v.control,3)+'%')+t('Timing · seconds',v.sec+' ['+v.ci.join(', ')+']')+t('Raw aperture · seconds',v.sap)+t('Changed shape · seconds',v.alt)+t('2026 vs trained line','+8.2 s [−6.8, +27.4]')+
   '<p>353.562915°, −42.061779°. Fit 2018–23, hold out 2026, leave 2025 for comparison. An earlier training cutoff shifts the answer. The 39 held-out events do not establish a change in period.</p>'
 }
 if(i===119){
  group='IFU';paths=['windows.csv','channels.npz','line27.py'];
  let z=d.line,key=['c1001','o001','sky1','sky2','sky3','sky4'][a],ap=[.26,.39,.52][b],v=z.rows.find(r=>r[0]===key&&r[1]===ap&&r[2]===[3.519,3.523][c]&&r[3]===[.004,.008][e]);
  let pos=z.sky[key]||[z.ra,z.dec];
  L=head('TN J0121+1320 · GO 7457','A hydrogen line test')+pick(0,['Combined','On source','Sky 1','Sky 2','Sky 3','Sky 4'])+
   svg27([z.traces[key+'_'+ap]],'Local sky removed · µJy','Observed wavelength · µm',v[4])+
   pick(2,['He II redshift','Carbon redshift'])+pick(3,['±0.004 µm','±0.008 µm'])+
   '<p>The gold mark predicts Paschen β at '+v[4]+' µm from z = '+v[2]+'. The sky mosaic has four separate patches. Each sky trace uses a covered position.</p>';
  R='<h3>'+key+' · '+ap+'″ radius</h3>'+pick(1,['0.26″','0.39″','0.52″'])+t('Aperture center',f(pos[0],6)+'°, +'+f(pos[1],6)+'°')+t('Excess · µJy',f(v[5]))+t('Control scatter · µJy',f(v[6]))+t('Controls at least as high',v[8]+' / '+v[7])+t('Radius at galaxy',f(z.kpc*ap)+' kpc')+
   '<p>The combined and on-source cubes share exposures. At the default setting the predicted window is stronger in all four background patches. The data do not isolate hydrogen emission from the galaxy.</p>'+button14('Locate TN J0121', "jump18('TN J0121+1320')",true)
 }
 tab(L,R+trace27(d.products.filter(r=>r.field===group),paths)+'<div class=row>'+labs.slice(114,120).map((j,k)=>button14(j,'study('+(114+k)+')',k===i-114)).join('')+'</div>')
 end()
}
