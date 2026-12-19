let trackId=221,beamId=12,jetIndex=3,gravCache,gravMode=false,trackRay=null;
function gravityDB(){
 if(!gravCache){let g=load('gravityPath');gravCache={gal:new Map(rowObjects(g.dwarfs).map(v=>[v.key,v])),moons:new Map(rowObjects(g.moons).map(v=>[v.code,v]))}}
 return gravCache
}
function tidalPanel(id,d){
 let m=gravityDB().moons.get(id);if(!m||!(d>0))return '';
 return '<h3>Gravity across this moon</h3>'+stat('Center to near side',(m.gradient_ms2*(m.a_km/d)**3).toExponential(3)+' m/s²')+stat('Periapsis / apoapsis',fmt(m.peri_apo_ratio,3)+' ×')+'<p class=warn>First-order differential pull. Internal heating also depends on spin, structure and energy dissipation.</p>'
}
function dwarfPanel(k){
 let v=gravityDB().gal.get(k);if(!v)return '';
 return '<button onclick="gravityLens(points[chosen].key)">Test galaxy gravity ↗</button><h3>Stellar dynamics</h3>'+stat('Velocity dispersion',fmt(v.vlos_sigma,2)+' km/s')+stat('3D half-light radius',fmt(v.r3_pc,1)+' pc')+stat('Mass within radius',v.mhalf_solar.toExponential(2)+' M☉')+stat('Mass / V light',fmt(v.mass_light,1)+' solar')+stat('Crossing time',fmt(v.cross_myr,1)+' Myr')+'<p class=warn>Wolf estimate for a spherical equilibrium system. Binaries, tides and rotation can bias it. High mass per unit light alone cannot establish the nature of dark matter.</p>'
}
function gravityMap(){go(0);scale(3,true);gravMode=true;choose(points.findIndex(v=>v.key==='draco_1'),true);zoom=5;choose(chosen,true);txt('caption','94 galaxies with stellar dispersion. Gold ≥100 solar mass-to-light units, teal below 100. Gray lacks an estimate.');queue()}
function drawRay(){
 let t=trackRay,p=[cos(t.gal_b*rad)*cos(t.gal_l*rad),cos(t.gal_b*rad)*sin(t.gal_l*rad),sin(t.gal_b*rad)];
 let mark=r=>project(p.map(x=>x*r));ctx.save();path([mark(0),mark(10)],"#020817",5);ctx.setLineDash([6,6]);path([mark(0),mark(10)],'#ffcd82',2);ctx.restore();
 for(let r of [1,2,5,10]){let [x,y]=mark(r);ring(x,y,5,'#ffd99c')}
}
function sightline(n){
 go(0);scale(2);zoom=1.6;trackRay=rowObjects(load('traces').model).find(v=>v.label===n);txt('caption','COSMOS direction · circles at trial distances of 1, 2, 5 and 10 kpc. Stellar distance remains unknown.');
 let t=trackRay;html('detail','<div class=ey>Direction only</div><h2>WFI '+n+'</h2>'+stat('Galactic ℓ / b',fmt(t.gal_l,3)+'° / '+fmt(t.gal_b,3)+'°')+'<p>The ray starts at the Sun. Rotate the Milky Way to see how steeply this view leaves the disk.</p>'+[1,2,5,10].map(k=>stat('Speed at '+k+' kpc',fmt(4.74047*t.mu*k,1)+' km/s')).join('')+'<button class=on onclick="openField(30)">Return to track</button>');queue()
}
function fieldNav(){
 return '<div class=row><button class=on onclick="openField(33)">Exposure test</button><button onclick="openField(30)">Star tracks</button><button onclick="openField(31)">Four filters</button><button onclick="openField(32)">Jet directions</button><button onclick="openField(28)">Sky fields</button></div>'
}
function scopeCanvas(id,w,h){return '<canvas id="'+id+'" width="'+w+'" height="'+h+'" style="width:100%;display:block;background:#040817;border-radius:12px;margin:12px 0"></canvas>'}
function trackView(){
 let data=load('traces'),get=k=>rowObjects(data[k]).filter(e=>e.label===trackId),r=get('model')[0],epochs=get('history'),ids=get('track_ids').filter(x=>x.closest&&x.stellar_flag===1),classic=ids.find(x=>x.survey==='cosmos2020c'),vis=get('epochs');
 tab(fieldNav()+'<div class=ey style="margin-top:18px">COSMOS &nbsp; / &nbsp; 2003 – 2026</div><h2>Two stars in a field of galaxies</h2><div class=row>'+[221,111].map(k=>'<button id=star'+k+' class="'+(k===trackId?'on':'')+'" onclick="trackId='+k+';study(30)">WFI '+k+'</button>').join('')+'<button id=playBlink>Play epochs</button></div>'+scopeCanvas('movie',1000,520)+'<div class=ey id=night></div><input id=historyIndex style="width:100%" aria-label="Image epoch" type=range min=0 max=3 value=0 step=1><p>North up, east left. Each stamp covers 4.04″. The ring follows the measured center. The cross stays at the Roman reference. Each image has its own brightness scale.</p><div class=row><button id=lineMap>Show direction in 3D ↗</button><button onclick="beamOpen(470)">Check against Gaia</button></div><h3>What the older exposures test</h3><p>Two pairs of Webb and Roman filters suggested the motion. The 2003 and 2011 Hubble positions are separate tests. The dots are measurements, the line is a straight fit.</p><p>Screened 1,067 detections. Of the 645 passing both image checks, 14 passed the shift test and ten linked to Gaia DR3. Two further compact sources show consistent Hubble tracks. Two extended or ambiguous sources remain unresolved.</p>',
 '<div class=ey>Roman catalog 413 · label '+trackId+'</div><h2>COSMOS2020 '+classic.ref_id+'</h2>'+stat('RA / Dec · 2026',fmt(r.ra,6)+'° / '+fmt(r.dec,6)+'°')+stat('2003 → 2026 shift',fmt(r.swing/1000,3)+'″')+stat('East / north · mas/yr',fmt(r.pm_e,2)+' / '+fmt(r.pm_n,2))+stat('Fitted motion',fmt(r.mu,2)+' mas/yr')+stat('2003 reference scatter · 95%',fmt(r.ref95,1)+' mas')+stat('Max omitted-date miss',fmt(Math.max(...epochs.map(e=>e.omitted_error)),1)+' mas')+'<p>Previously cataloged as a star. No close Gaia DR3 or DR4 match in the queried field. Distance and radial velocity remain open. The fit is exploratory and uses a shared image registration.</p><h3>What speed would that imply?</h3><input id=trialPc type=range min=100 max=5000 step=50 value=500 style="width:100%" aria-label="Trial distance in parsecs"><div id=trialRead></div><h3>2030.0 · predicted direction</h3>'+stat('RA / Dec',get('forecast').filter(v=>v.year===2030).map(v=>fmt(v.ra,7)+'° / '+fmt(v.dec,7)+'°'))+'<p class=warn>Linear projection from the Roman centroid, without parallax or acceleration. Decimal places aid lookup.</p><details><summary>Cross-identifications</summary>'+ids.map(x=>stat(({cosmos2020c:'Classic',cosmos2020f:'Farmer',cosmos2015:'COSMOS2015'})[x.survey],x.ref_id+' · '+fmt(x.sep,3)+'″')).join('')+'<p>Galaxy-template redshifts are inapplicable to these stellar classifications.</p></details><h3>Eight Roman visits</h3>'+vis.map(e=>skyLink(e.frame,e.ra,e.dec,e.utc.slice(5,16).replace('T',' ')+' · '+e.band)).join(' ')+'<p>Other compact sources show similar program-to-program shifts in flux. Variability is unconfirmed.</p>');
 let c=$('movie'),g=c.getContext('2d'),slider=$('historyIndex'),im=new Image(),playing=false;
 function paint(){
  if(!im.naturalWidth)return;
  let j=+slider.value,e=epochs[j];txt('night',['Hubble ACS F814W','Hubble ACS F814W','Webb NIRCam F150W','Roman WFI F158'][j]+'  ·  '+e.night);
  g.fillStyle='#040812';g.fillRect(0,0,1000,520);g.drawImage(im,101*j,0,101,101,0,0,500,500);
  function line(x,y,u,v,col,w=2){g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(u,v);g.stroke()}
  function ring(x,y,d,col){g.strokeStyle=col;g.lineWidth=3;g.beginPath();g.arc(x,y,d,0,2*pi);g.stroke()}
  function label(s,x,y,col='#b8cde6'){g.font='22px system-ui';g.fillStyle=col;g.fillText(s,x,y)}
  line(236,250,264,250,'#ffca86');line(250,236,250,264,'#ffca86');ring(250-e.east/8.08,250-e.north/8.08,34,'#76f8de');
  label('1″',33,440);line(33,458,157,458,'#fff',4);
  label('Sky position   /   mas',550,52);let scale=trackId===221?.51:1.17;
  let point=(x,y)=>[757-scale*(x-epochs[0].east/2),271-scale*(y-epochs[0].north/2)];
  for(let k=-2;k<=2;k++){let u=759+k*84,v=270+k*84;line(u,84,u,456,'#233148');line(558,v,958,v,'#233148')}
  line(...point(epochs[0].fit_e,epochs[0].fit_n),...point(epochs[3].fit_e,epochs[3].fit_n),'#ffce88',3);
  epochs.forEach((t,i)=>{let [x,y]=point(t.east,t.north);ring(x,y,i===j?14:6,i===j?'#86ffe5':'#c2d6f1');label(t.night.slice(0,4),x-25,y+(i%2?37:-20))});
  label('N ↑   E ←',562,492);line(785,485,785+100*scale,485,'#fff',4);label('100',919,492);
 }
 im.onload=paint;im.src=load('trackPlate'+trackId);slider.oninput=paint;
 $('lineMap').onclick=()=>sightline(trackId);
 $('trialPc').oninput=()=>{let d=+$('trialPc').value;html('trialRead',stat('Assumed distance',fmt(d,0)+' pc')+stat('Across the sky',fmt(.00474047*r.mu*d,2)+' km/s')+stat('Light travel',fmt(3.26156*d,0)+' yr'))};$('trialPc').oninput();
 let timer;
 $('playBlink').onclick=()=>{playing=!playing;txt('playBlink',playing?'Pause':'Play epochs');clearInterval(timer);if(playing)timer=setInterval(()=>{if(!$('movie')||$('movie')!==c||page!==1){clearInterval(timer);return}if(!document.hidden){slider.value=(+slider.value+1)%4;paint()}},850)}
}
function beamOpen(j){beamId=j;openField(31)}
function beamView(){
 let d=load('beamInfo'),frames=rowObjects(d.frames),rows=rowObjects(d.items),hunt=rowObjects(load('huntInfo')),index=beamId,mode='all';
 tab(fieldNav()+'<h2>One direction, four filters</h2><div class=row><select id=groupBeam aria-label="Selection"><option value=all>All 493 directions</option><option value=high>Redshift above 4</option><option value=two>Two peaks in both bands</option><option value=star>Gaia sightlines</option><option value=hunt>14 motion leads</option></select><select style="max-width:100%" id=pickBeam aria-label="Source"></select><button id=nextBeam>Next →</button></div>'+scopeCanvas('quad',850,903)+'<button id=markQuad>Hide peaks</button><p>4.04″ square per filter. North up, east left. The scale follows each stamp independently. Blank panels lack usable coverage. Color, brightness and profile width can differ across filters and instruments.</p>','');
 let drawPeaks=true;
 function chooseBeam(){
  let leads=mode==='hunt',r=leads?hunt[index]:rows[index],q=leads?'WFI '+r.label:r.name;
  let j=leads?index:index%24,im=new Image(),can=$('quad'),g=can.getContext('2d');can.frame=im;
  im.onload=()=>{if(can.frame!==im)return;g.fillStyle='#050b17';g.fillRect(0,0,850,903);
   ['F150W','F277W','F106','F158'].forEach((k,n)=>{
    let x=13+(n%2)*420,y=47+Math.floor(n/2)*449,f=frames[r[k+'_frame']];
    g.fillStyle=n<2?'#8cebd4':'#f3c381';g.font='23px system-ui';g.fillText((n<2?'Webb':'Roman')+'  '+k+'    '+(f?.date||'no frame'),x+5,y-14);g.drawImage(im,101*n,j*101,101,101,x,y,398,398);
    if(drawPeaks&&!leads&&n<2)for(let p of [1,2])if(r[k+'_x'+p]!=null){g.strokeStyle=p===1?'#8effdf':'#ffc081';g.lineWidth=2;g.beginPath();g.arc(x+398*(r[k+'_x'+p]+.5)/101,y+398*(r[k+'_y'+p]+.5)/101,17,0,2*pi);g.stroke()}
   })
  };im.src=load(leads?'huntStamps':'stamps'+Math.floor(index/24));
  let s='<div class=ey>Matched image field</div><h2 style="overflow-wrap:anywhere">'+q+'</h2>'+stat('RA / Dec',fmt(r.ra,6)+'° / '+fmt(r.dec,6)+'°');
  if(leads){s+=stat('F150W → F158',fmt(r.primary_offset,1)+' mas')+stat('Two-vector difference',fmt(r.consistency,1)+' mas')+stat('Gaia match',r.source_id||'Unmatched')+skyLink(413,r.ra,r.dec,'Roman record')+([221,111].includes(r.label)?'<button onclick="trackId='+r.label+';openField(30)">Hubble check ↗</button>':'')+'<p>Two-band motion screen. Extended sources or changing blends can pass both criteria. Catalog label is local to frame 413.</p>'}
  else if(r.source_id){s+=stat('Gaia motion',fmt(r.pm,2)+' mas/yr')+stat('Baseline',fmt(r.dt,3)+' years')+stat('Expected shift',fmt(r.pm*r.dt,2)+' mas')+(r.valid&&r.offset!=null?stat('Measured shift',fmt(r.offset,2)+' mas')+stat('Vector mismatch',fmt(r.motion_resid,2)+' mas')+stat('Galaxy references',r.ref_n):'<p>Withheld after quality or reference cuts.</p>')+'<p>Webb F150W and Roman F158 with a field offset correction. Among 18 usable stellar positions the median Gaia vector mismatch is 5.8 mas.</p>'}
  else{s+=stat('Redshift',r.z)+stat('Lookback',fmt(r.time,3)+' Gyr')+stat('Two peaks align',r.aligned_two?'Yes':'Unconfirmed')+(r.aligned_two?stat('F150W spacing',fmt(r.F150W_gap,3)+'″')+stat('If at one redshift',fmt(r.F150W_gap*r.kpc_arcsec,2)+' kpc'):'')+'<p>29 directions have paired peaks consistent in two Webb filters. A knot, overlapping galaxy, blended light or instrumental structure can produce a second peak. The redshift applies to the catalog association.</p><button class=on onclick="goSky(2,&quot;'+q+'&quot;)">Roman visits ↗</button> <button onclick="level(5,&quot;'+q+'&quot;)">3D location ↗</button>'}
  html('rhs',s+'<h3>Follow the evidence</h3><div class=row><button onclick="beamOpen(0)">Highest redshift</button><button onclick="beamOpen(470)">Gaia control</button><button onclick="openField(30)">23-year baseline</button></div>')
 }
 function populate(){let t=mode==='hunt'?hunt:rows;html('pickBeam',t.map((r,i)=>mode==='all'||mode==='hunt'||mode==='star'&&r.source_id||mode==='two'&&r.aligned_two||mode==='high'&&r.z>4?opt(i,r.name||'WFI '+r.label):'').join(''));if(mode==='all')$('pickBeam').value=index;index=+$('pickBeam').value;chooseBeam()}
 $('groupBeam').onchange=e=>{mode=e.target.value;index=0;populate()};$('pickBeam').onchange=e=>{index=+e.target.value;chooseBeam()};
 $('nextBeam').onclick=()=>{let p=$('pickBeam');p.selectedIndex=(p.selectedIndex+1)%p.length;p.onchange({target:p})};
 $('markQuad').onclick=()=>{drawPeaks=!drawPeaks;txt('markQuad',drawPeaks?'Hide peaks':'Show peaks');chooseBeam()};populate()
}
function seeJet(i){jetIndex=i;openField(32)}
function jetsView(){
 let rows=rowObjects(load('jetInfo')),r=rows[jetIndex];
 tab(fieldNav()+'<h2>Gas in motion · Carina</h2><div class=row><select id=jetChoice aria-label="Molecular outflow">'+rows.map((x,i)=>opt(i,'MHO '+x.MHO)).join('')+'</select><button onclick="seeJet((jetIndex+1)%24)">Next →</button><button id=jetAxis>Hide axis</button></div>'+scopeCanvas('jetPlate',960,815)+'<p>Webb NIRCam · 3 June 2022. Each panel spans 22.48″. The large panel emphasizes small structures after subtracting the broad filter. Dark rings around bright stars can be subtraction artifacts. East lies to the left.</p>',
 '<div class=ey>Reiter et al. · molecular outflows</div><h2>MHO '+r.MHO+'</h2>'+stat('RA / Dec',fmt(r.ra,5)+'° / '+fmt(r.dec,5)+'°')+(r.pa==null?'<p>No published direction used.</p>':stat('Axis east of north',r.pa+'°')+'<h3>Is excess light aligned?</h3>'+stat('0.8 × continuum',fmt(r.ratio8,2)+' ×')+stat('1.0 × continuum',fmt(r.ratio10,2)+' ×')+stat('1.2 × continuum',fmt(r.ratio12,2)+' ×')+'<p>Each ratio compares the published axis with the median of 36 trial directions. Values above one favor the proposed direction. The directions were identified from overlapping evidence.</p>')+stat('Nearest secure candidate','Row '+r.near_seq)+stat('Separation',fmt(r.near_arcsec,2)+'″')+'<p>Proximity alone cannot identify the driving star. The narrow filter includes a molecular hydrogen line. Its excess is a proxy for possible line emission.</p><button id=seeRegion>Find candidate on Roman plate ↗</button>');
 $('jetChoice').value=jetIndex;$('jetChoice').onchange=e=>seeJet(+e.target.value);$('seeRegion').onclick=()=>goSky(0,'cliff'+r.near_seq);
 let im=new Image(),c=$('jetPlate'),g=c.getContext('2d'),axis=true;
 function draw(){if(!im.naturalWidth)return;g.fillStyle='#030916';g.fillRect(0,0,960,815);g.font='21px system-ui';g.fillStyle='#c7eee7';
  [[0,630,40,320,'F444W'],[1,630,405,320,'F470N'],[2,9,40,610,'Local excess · F470N − F444W']].forEach(([i,x,y,d,t])=>{g.fillText(t,x,y-10);g.drawImage(im,281*i,0,281,281,x,y,d,d)});
  if(axis&&r.pa!=null){let s=266*sin(rad*r.pa),t=266*cos(rad*r.pa);g.strokeStyle='#ffbf65';g.lineWidth=3;g.setLineDash([9,8]);g.beginPath();g.moveTo(314+s,345+t);g.lineTo(314-s,345-t);g.stroke();g.setLineDash([])}
  g.fillText('5″',18,700);g.fillRect(18,710,136,4);g.fillText('N ↑   E ←',494,711);g.fillText('22.48″   ·   0.26 pc if the distance is 2.389 kpc',18,778)
 }
 im.onload=draw;im.src=load('flowPlate'+jetIndex);$('jetAxis').onclick=()=>{axis=!axis;txt('jetAxis',axis?'Hide axis':'Show axis');draw()}
}
