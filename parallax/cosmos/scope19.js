let cache19={},pick19=174,band19='color',zoom19=false,overlay19=true,track19=577,frame19=4,orbit19=0,phase19=0,range19=false,filter19='F466N',hit19=0;
function data19(k){return cache19[k]??=load(k+'19')}
function halo19(g,x,y,r,c,w=2){g.lineWidth=w;g.strokeStyle=c;g.beginPath();g.arc(x,y,r,0,2*pi);g.stroke()}
function plate19(url,list,sel,width,cb,vectors=false,wide=false){
 let {cv,g,dot,line,say}=tenPlot('sky19'),img=new Image(),f=zoom19&&!wide?4:1,side=401/f,
 ox=clamp(sel.x-side/2+.5,0,401-side),oy=clamp(sel.y-side/2+.5,0,401-side),scale=820/side;
 let pos=r=>[(r.x+.5-ox)*scale,(r.y+.5-oy)*scale];
 img.onload=()=>{
  g.drawImage(img,ox,oy,side,side,0,0,820,820);
  if(!wide){
   if(overlay19)for(let r of list){
    let [x,y]=pos(r);if(x<0||y<0||x>820||y>820)continue;
    if(vectors){line(x,y,x-2*r.east*f**.5,y-2*r.north*f**.5,r.held?'#ffd38e':'#67e9eac7',2);dot(x,y,'#85e9e0',2)}
    else if(r.repeat)halo19(g,x,y,5,r.change212<0?'#59ecd2a3':'#ffbd7899',1.5)
   }
   let [x,y]=pos(sel);halo19(g,x,y,16,'#000',6);halo19(g,x,y,16,'#fff',3);line(x+18,y,x+35,y,'#fff',2);
   let tx=clamp(x+27,14,706),ty=clamp(y-18,40,735);g.fillStyle='#040c1cdc';g.fillRect(tx-6,ty-26,101,36);say((vectors?'GC ':'B ')+(sel.id??sel.track),tx,ty,'white',23)
  }
  g.fillStyle='#040c1cce';g.fillRect(0,762,820,58);let n=width>20?(f===1?5:1):(f===1?2:.5);
  line(24,790,24+n*820*f/width,790,'white',4);say(n+'″',41+n*820*f/width,798,'#e4f5ff',23);say('N ↑     E ←',660,798,'#cceafa',23)
 };
 img.src=url;
 cv.style.cursor=wide?'default':'crosshair';
 cv.onclick=e=>{if(wide)return;let b=cv.getBoundingClientRect(),d=Infinity,k;
 for(let r of list){let [x,y]=pos(r),v=Math.hypot(x-820*(e.clientX-b.left)/b.width,y-820*(e.clientY-b.top)/b.height);if(v<d){k=r;d=v}}
 if(k&&d<60)cb(k)}
}
function toggles19(){return `<div class=row>${button14(zoom19?'Full field':'4× detail','zoom19=!zoom19;study(lab)',zoom19)}${button14(overlay19?'Hide markers':'Show markers','overlay19=!overlay19;study(lab)',overlay19)}</div>`}
function select19(id,list,value,change){
 let el=$(id);el.replaceChildren(...list.map(([k,v])=>new Option(v,k)));el.value=value;el.onchange=()=>change(el.value)
}
function cloudView19(){
 let d=data19('cloud'),stars=rowObjects(d.stars),s=stars.find(r=>r.id===pick19),c=rowObjects(d.checks).filter(r=>r.id===s.id),n=rowObjects(d.native).filter(r=>r.id===s.id),v=rowObjects(d.catalog).find(r=>r.id===s.id);
 let obs=d.images[band19],labels={color:'Webb composite',b212:'Webb F212N',b212a:'Webb F212N · A',b212b:'Webb F212N · B',b480:'Webb F480M',b480a:'Webb F480M · A',b480b:'Webb F480M · B',b21310:'Roman F213 · WFI10',b21311:'Roman F213 · WFI11',b213:'Roman F213 · WFI02',b210:'Webb F210M',b405:'Webb F405N',b466:'Webb F466N',b410:'Webb F410M',b770:'Webb F770W',b360:'Webb F360M',b158:'Roman F158',b184:'Roman F184'};
 let pct=a=>(a>0?'+':'')+fmt(a,1)+'%', detail=d.detail['b212_'+s.id];
 tab(menu16()+`<div class=ey>Milky Way · Sagittarius B2</div><h2>Stars behind the dust</h2>
 <select id=layer19 aria-label="Image and observation date" style="width:100%"></select>
 ${scopeCanvas('sky19',820,820)}
 ${toggles19()}<p>${band19==='color'?'Blue marks 2.12 μm, green 4.05 μm and red 7.7 μm. ':''}Purple marks missing data. Teal circles mark brightening at 2.12 μm, amber fading, including small changes consistent with noise. Tap a source to inspect it.</p>
 <p>Webb and Roman share this 44″ field. Of ${fmt(d.n)} peaks, ${stars.length} passed the color checks and ${d.nrep} passed both repeat tests. The cloud is about 26,000 light years away. Individual stars can lie in front or behind.</p>
 <div class=row><button onclick="watch20=pick19;openField(71)">October repeats ↗</button><button onclick="jump18('Sagittarius B2')">Find on 3D sky ↗</button><button onclick="filter19='F466N';hit19=0;openField(70)">Follow 4.66 μm ↗</button></div>`,
 `<div class=ey>Follow-up targets · local IDs</div><h2>B ${s.id}</h2>
 <div class=row>${[174,688,309,45].map(k=>button14('B '+k,'pick19='+k+';study(67)',s.id===k)).join('')}</div>
 <select id=obj19 aria-label="Cloud source" style="width:100%"></select>
 ${stat('RA / Dec · approx.',fmt(v.ra,6)+'° / '+fmt(v.dec,6)+'°')+stat('Nearest VVV entry',fmt(v.separation_as,2)+'″')}
 ${n.length?`<h3>Brightness change since 2024</h3><p>Webb · September 2024 → September 2026. The percentages use 40 nearby reference sources per target. The three leads cleared 0.10 mag in both Webb bands and at least two Roman checks.</p>
 ${n.map(r=>stat('F'+r.filter+(r.filter===212?'N':'M')+' · native pixels',pct(r.percent))+(detail?`<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5px">${['','a','b'].map((k,i)=>`<div><img style="display:block;width:100%;margin:0" alt="Webb local cutout" src="${d.detail['b'+r.filter+k+'_'+s.id]}"><small>${['2024','2026 A','2026 B'][i]}</small></div>`).join('')}</div>`:'')+`<small>${r.count} estimates · ${fmt(r.min,3)} to ${fmt(r.max,3)} mag</small>`).join('')}
 <p>Positive changes in magnitude mean fading. The range covers two aperture sizes and two pointings five hours apart. They share the 2024 baseline. A close blend or changing background could bias both.</p>`:'<p>This source did not pass both repeat checks.</p>'}
 <h3>Roman check</h3>${c.filter(r=>r.comparison>2000||r.comparison===213).map(r=>stat(r.comparison===213?'Oct 19 · WFI02':'Oct 8 · WFI'+String(r.comparison).slice(-2),fmt(r.mag,3)+' mag')).join('')||'<p>No usable cross-filter measurement.</p>'}
 <p>Roman F213 versus Webb F210M in 2024, relative to local stars. The filters and resolution differ. Missing rows failed quality checks.</p>
 <h3>At 4.66 μm</h3>${stat('Continuum deficit',fmt(s.depth,2)+' mag')+stat('Wider aperture',fmt(s.wide,2)+' mag')+stat('Field median',fmt(d.median,2)+' mag')}
 <p>CO gas and ice can absorb here. This color alone cannot separate them or identify the changing source. B 174 lies beside bright nebulosity. B 688 has masked Roman pixels nearby.</p>`);
 select19('layer19',Object.keys(labels).map(k=>[k,labels[k]+' · '+d.images[k][0].replace('T',' ')]),band19,v=>{band19=v;study(67)});
 function pick(id){pick19=+id;study(67)}
 select19('obj19',stars.map(r=>[r.id,'B '+r.id+' · '+fmt(r.depth,2)+' mag deficit']),pick19,pick);
 plate19(obs[1],stars,s,44.11,r=>pick(r.id))
}
function motionView19(){
 let d=data19('nucleus'),stars=rowObjects(d.stars),s=stars.find(r=>r.track===track19),wide=frame19>=7;
 tab(menu16()+`<div class=ey>Galactic center · 8.277 kpc assumed</div><h2>Motion around Sagittarius A*</h2>
 <select id=epoch19 aria-label="Galactic center image" style="width:100%"></select>${scopeCanvas('sky19',820,820)}
 ${wide?'<p>Roman context spans 44″. The Webb measurement field spans the central 14″. Many bright cores are masked in purple.</p>':toggles19()+'<p>Positions refer to 2022. Vectors exaggerate relative motion. Gold marks catalog checks on held-out rows. Purple marks missing pixels. Tap a track for details.</p>'}
 <div class=row><button onclick="jump18('Sgr A* field')">Find on 3D sky ↗</button><button onclick="openField(68)">Model the inner orbits ↗</button></div>`,
 `<div class=ey>Relative astrometry · Webb</div><h2>GC ${s.track}</h2><select id=star19 aria-label="Track" style="width:100%"></select>
 ${stat('Approx. RA / Dec',fmt(s.ra,6)+'° / '+fmt(s.dec,6)+'°')+stat('East / north · mas per year',fmt(s.east)+' / '+fmt(s.north))+stat('Projected speed at 8.277 kpc',fmt(s.km_s,1)+' km/s')+stat('F182M fit residual',fmt(s.rms)+' mas')+stat('F212N vector difference',fmt(s.delta)+' mas/yr')}
 <h3>Can we recover the older motions?</h3>
 ${s.table_row?stat('Fritz et al. · table 9 row',s.table_row)+stat('Offset after propagation',fmt(s.gap_mas)+' mas')+stat('Motion difference',fmt(s.diff)+' mas/yr')+stat('Registration sample',s.held?'Held out':'Calibration subset')+(s.rv!=null?stat('Catalog radial velocity',fmt(s.rv,1)+' km/s'):''):'<p>No close mutual match to the earlier catalog.</p>'}
 <p>Three F182M visits span 2022–25. A second fit uses three F212N visits from 2022–23. Of ${d.initial} paired tracks, ${d.tested} passed the fit checks and ${stars.length} agreed within 2 mas per year.</p>
 <p>The median difference from earlier motions was ${fmt(d.median)} mas per year for ${d.held} matches held out of the catalog alignment. The match uses propagated positions, so the check is partly dependent on the catalog.</p>
 <p>The September 2025 F212N image missed predictions by a median ${fmt(d.stress,1)} mas among matched tracks. It stays visible as a check, outside the fits. Speeds depend on distance and local frame. These tracks have no assigned S-star identities.</p>`);
 select19('epoch19',d.images.map(([k,t],i)=>[i,(i<7?'Webb ':'Roman ')+k+' · '+t+(i===3?' · check':'')]),frame19,v=>{frame19=+v;study(69)});
 function pick(k){track19=+k;study(69)}
 select19('star19',stars.map(r=>[r.track,'GC '+r.track+' · '+fmt(r.mu)+' mas/yr']),track19,pick);
 plate19(d.images[frame19][2],stars,s,wide?44.11:14.035,r=>pick(r.track),true,wide)
}
function gravityView19(){
 let all=rowObjects(data19('apsides')),s=all[orbit19],gc=orbit19<4,exo=orbit19>=12;
 let group=range19&&!exo?all.slice(gc?0:4,gc?4:12):[s],colors=['#6af0dd','#ffb06c','#b098ff','#79baff','#fed18b','#9efbdd','#ccddff','#ffac85'];
 tab(menu16()+`<div class=ey>Gravity · three orbital regimes</div><h2>Closest approach</h2>
 <div class=row>${[0,1,2,3,4,6,12].map(i=>button14(i===12?'Exoplanets':all[i].name,'orbit19='+i+';phase19=0;study(68)',i===orbit19)).join('')}</div>
 <select id=body19 aria-label="Choose orbit" style="width:100%"></select>
 ${scopeCanvas('grav19',820,720)}
 <div class=row><button id=peri19>Pericenter</button><button id=apo19>Apocenter</button>${exo?'':button14(range19?'Isolate orbit':'Show system','range19=!range19;study(68)',range19)}</div>
 <p id=when19></p><input aria-label="Orbital phase" style="width:100%" id=time19 type=range min=-.5 max=.5 step=.0001 value="${phase19}">
 <p>Drag to rotate. Move the slider through one model orbit. ${exo?'Only the orbital shape is shown. The orientation and current phase are unknown here.':'The selected orbit is highlighted. Dots along it are equally spaced in time.'} Symbols are enlarged.</p>`,
 `<div class=ey>${gc?'Galactic center':exo?'Planetary system':'Solar System'}</div><h2 id=name19></h2><div id=now19></div>
 <h3>At closest approach</h3>${stat('Distance',fmt(s.closest,5)+' AU')+stat('Speed',fmt(s.vmax,1)+' km/s')+stat('Light travel to center',interval18(s.light_s))+stat('Orbital period',fmt(s.period,5)+' years')+stat('Eccentricity',fmt(s.e,5))}
 <h3>Relativistic effects</h3>${stat('Advance per orbit',fmt(s.advance_as,6)+'″')+stat('Advance per century',fmt(s.century_as,4)+'″')+stat('Redshift equivalent at closest',fmt(s.redshift_kms,5)+' km/s')}
 <p>Mercury’s model advance is ${fmt(all[4].century_as,2)}″ per century. S2 reaches ${fmt(all[0].advance_as/60,2)} arcminutes in a single orbit. Gravitational redshift and transverse Doppler shift contribute to the displayed velocity equivalent.</p>
 <p>These are two-body calculations. The ellipses stay fixed. The first-order relativistic estimates omit spin, surrounding mass, tides and perturbations. ${gc?'The four orbits use GRAVITY’s published fit for a 4.297 million solar mass center. These are separate from our Webb tracks.':exo?'NASA archive composite values may combine different fits.':'Planet elements use J2000.'}</p>
 <div class=row><button id=jump19 class=on>${gc?'Explore stellar motion':exo?'Explore host system':'Solar System map'} ↗</button><button onclick="openField(8)">Galaxy rotation ↗</button></div>`);
 txt('name19',s.name+' · '+s.host);
 $('jump19').onclick=()=>gc?openField(69):exo?openPlanets(s.host):level(0,s.name);
 select19('body19',all.map((r,i)=>[i,r.name+' · '+r.host]),orbit19,v=>{orbit19=+v;phase19=0;study(68)});
 let cv=$('grav19'),R=group.length===1?s.a:Math.max(...group.map(v=>v.far)),k=301/R;
 function xyz(r,E){
  let i=r.inc*rad,o=r.node*rad,w=r.omega*rad,U=r.a*(cos(E)-r.e),V=r.a*Math.sqrt(1-r.e*r.e)*sin(E);
  let u=U*cos(w)-V*sin(w),v=U*sin(w)+V*cos(w),a=cos(o)*u-sin(o)*cos(i)*v,b=sin(o)*u+cos(o)*cos(i)*v;
  return gc?[b,a,sin(i)*v]:[a,b,sin(i)*v]
 }
 function ecc(r,p){let M=2*pi*(p-Math.round(p)),E=M;for(let j=0;j<30;j++){let t=(E-r.e*sin(E)-M)/(1-r.e*cos(E));E-=clamp(t,-.65,.65);if(Math.abs(t)<1e-11)break}return E}
 let redraw=orbitDrag16(cv,proj=>{
  let center=group.length===1?proj(xyz(s,0).map(x=>-s.e*x/(1-s.e))):[0,0],cx=410-k*center[0],cy=352+k*center[1];
  let {g,dot,line,say}=tenPlot(cv.id),pos=(r,E)=>{let [a,b,z]=proj(xyz(r,E));return [cx+a*k,cy-b*k,z/R]};
  let q=g.createRadialGradient(cx,cy,0,cx,cy,355);q.addColorStop(0,'#174157');q.addColorStop(1,'#040b18');dot(cx,cy,q,355);
  for(let j=1;j<5;j++){
   g.beginPath();for(let i=0;i<=96;i++){let [x,y]=proj([j*79*cos(i*pi/48),j*79*sin(i*pi/48),0]);g.lineTo(cx+x,cy-y)}g.lineWidth=1.4;g.strokeStyle='#98c6ec29';g.stroke()
  }
  let glow=g.createRadialGradient(cx,cy,0,cx,cy,42);glow.addColorStop(0,'#ffdb97');glow.addColorStop(.3,'#ee975588');glow.addColorStop(1,'#fa852000');dot(cx,cy,glow,42);dot(cx,cy,gc?'#02050b':'#fff6cb',8);halo19(g,cx,cy,9,'#ffca84',2);
  for(let r of group){
   let c=r===s?'#77ffed':colors[1+group.indexOf(r)%7],prev=pos(r,0);
   for(let i=1;i<=240;i++){let u=pos(r,i*pi/120);line(prev[0],prev[1],u[0],u[1],c+(u[2]>0?'ed':'75'),r===s?3.4:1.9);prev=u}
   if(r===s)for(let i=0;i<24;i++){let [x,y]=pos(r,ecc(r,i/24));dot(x,y,c,3.2)}
   let E=ecc(r,(phase19*s.period+(s.peri||0)-(r.peri||0))/r.period),[x,y]=pos(r,E);
   if(r===s){line(cx,cy,x,y,'#ffe7c6a1',2);halo19(g,x,y,14,c,2)}
   dot(x,y,c,r===s?7:5);say(r.name,clamp(x+17,7,785-g.measureText(r.name).width),y-12,c,21)
   if(r===s){
    let dist=r.a*(1-r.e*cos(E)),vel=29.78469*Math.sqrt(r.mass*(2/dist-1/r.a));
    html('now19',stat('Model radius',fmt(dist,5)+' AU')+stat('Orbital speed',fmt(vel,2)+' km/s')+stat('Light crossing time',interval18(dist*499.00478)));
    txt('when19',(exo?'Phase '+fmt(phase19*100,2)+'%':'Model year '+fmt(s.peri+phase19*s.period,4).replace(',',''))+' · '+fmt(phase19*s.period*365.25,2)+' days from closest approach')
   }
  }
  line(26,678,105,678,'#dfefff',4);say(fmt(R/4,5)+' AU',120,686);say('DRAG TO ROTATE',595,686,'#8aaec5',18)
 });
 function phase(t){phase19=+t;$('time19').value=t;redraw()}
 $('time19').oninput=e=>phase(e.target.value);$('peri19').onclick=()=>phase(0);$('apo19').onclick=()=>phase(.5)
}
function linesView19(){
 let d=data19('bands'),keys=Object.keys(d.curves),c=d.curves[filter19],lines=rowObjects(d.lines).filter(r=>r.band===filter19),win=rowObjects(d.windows).filter(r=>r.band===filter19),s=lines[hit19],col=['#faab7b','#7af7c1','#88c7ff','#bc9dfc'];
 tab(menu16()+`<div class=ey>Infrared · expansion of the universe</div><h2>One filter, many distances</h2>
 <div class=row>${keys.map((k,i)=>button14(k,'filter19=Object.keys(data19(&quot;bands&quot;).curves)['+i+'];hit19=0;study(70)',k===filter19)).join('')}</div>
 ${scopeCanvas('pass19',840,620)}
 <p>Tap a spectral line. The curve is the filter response relative to its peak. Colored marks show where redshift places measured emission lines in distant galaxies.</p>
 ${win.map((r,i)=>stat(tag17(col[i],r.species)+' · '+r.hits+' matches','z '+fmt(r.zmin,3)+' – '+fmt(r.zmax,3))).join('')}
 <p>At 4.66 μm, nearby carbon monoxide can absorb light. In a different direction, oxygen emission from a galaxy near redshift 8.3 can reach the same filter. Spectra distinguish these cases.</p>`,
 `<div class=ey>JADES · NIRSpec</div><h2>${filter19} · ${lines.length} matches</h2>
 <select id=line19 aria-label="Spectrum" style="width:100%"></select>
 ${stat('Line',s.species)+stat('Redshift',fmt(s.z,5))+stat('Observed wavelength',fmt(s.wave,5)+' μm')+stat('Relative response',fmt(s.throughput*100,1)+'%')+stat('Minimum signal / noise',fmt(s.sn,1))+stat('Light travel',fmt(s.time,3)+' billion years')+stat('Comoving distance',fmt(s.mpc/1000,3)+' Gpc')}
 <div class=row><button class=on id=deep19>Locate galaxy in 3D ↗</button><button id=near19>Visit nearby field ↗</button></div>
 <h3>From measured spectra to predicted colors</h3>
 <p>We use 482 JADES targets with redshift flags A or B. Each line must reach signal-to-noise 5 in both selected reductions and fall at or above half the peak response. The reductions can share photons. Overlapping filters can count a line twice.</p>
 <p>These are predicted filter overlaps. The distant galaxies and the Galactic center are separate sightlines. An empty range means no qualifying line in this sample.</p>`);
 let {line,dot,say,g,cv}=tenPlot('pass19'),X=w=>78+705*(w-c[0][0])/(c.at(-1)[0]-c[0][0]),Y=t=>361-282*t;
 for(let j=0;j<5;j++){let y=Y(j*.25);line(78,y,784,y);say(j*25+'',19,y+8);say(fmt(c[0][0]+j*(c.at(-1)[0]-c[0][0])/4,3),47+176*j,584)}
 say('Response  %',24,38);say('μm',768,611);let p;
 for(let [w,t] of c){let x=X(w),y=Y(t);line(x,y,x,361,'#66cee72e',4);if(p)line(...p,x,y,'#9cddfa',3);p=[x,y]}
 let pts=[];
 for(let r of lines){let i=win.findIndex(v=>v.species===r.species),x=X(r.wave),y=405+39*i;pts.push([x,y]);line(x,y-12,x,y+12,col[i],3);if(r===s){line(x,Y(r.throughput),x,y,'#e9ffffaa',2);dot(x,Y(r.throughput),'#ffffff',8);halo19(g,x,y,15,'#fff',3)}}
 win.forEach((r,i)=>say(r.species,11,412+i*39,col[i],18));
 function pick(k){hit19=+k;study(70)}
 select19('line19',lines.map((r,i)=>[i,r.species+' · '+r.target]),hit19,pick);
 cv.onclick=e=>{let b=cv.getBoundingClientRect(),a=pts.map(([x,y])=>Math.hypot(x-840*(e.clientX-b.left)/b.width,y-620*(e.clientY-b.top)/b.height));pick(a.indexOf(Math.min(...a)))};
 $('deep19').onclick=()=>level(5,s.target);$('near19').onclick=()=>{if(filter19==='F182M')openField(69);else{band19='b'+filter19.slice(1,4);openField(67)}}
}
