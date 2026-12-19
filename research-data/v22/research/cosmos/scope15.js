let galIndex15=46,dist15=3,span15=3,az15=.53,el15=.49,paint15=0,volumeCache15,starCache15,ulxCache15,clockCache15,colorIndex15=1,mark15=0,ap15=22,fil15='hst',mag15=0,ring15=0,night15=0,step15=17,arc15=.1;
const aqua15='#7ce7da',amber15='#ffc38b',cool15='#a2bcdb',nav15=()=>'<div class="row sky13">'+[60,55,51,52,53,54,59,50,42].map(i=>button14(labs[i],'openField('+i+')',i===lab)).join('')+'</div>';
function loadV15(){if(!volumeCache15){let d=load('volume15');volumeCache15={g:rowObjects(d.g),d:rowObjects(d.d)}}return volumeCache15}
function loadU15(){if(!ulxCache15){let d=load('ulx15');for(let k of ['optical_test','ifu_bins','ulx_flux','ulx_compare','optical_stars'])d[k]=rowObjects(d[k]);ulxCache15=d}return ulxCache15}
function vDist15(){return loadV15().d[dist15].distance}
function skymark15(name,ra,dec,d,origin){custom13={family:'field15',name,ra,dec,pc:d*1e6,origin};openField(42)}
function distanceMenu15(fn){chooser14('dd15',[[0,'1.86 Mpc · ULX paper'],[1,'2.089 Mpc · dwarf database'],[2,'2.08 Mpc · group catalog'],[3,'2.15 Mpc · nearby catalog']],dist15,v=>{dist15=+v;fn()})}
function volGo15(i){galIndex15=i;openField(51)}
function volumeView15(){
 let db=loadV15(),a=db.g[galIndex15],b=db.g[a.main_id],n=db.g[a.near_id],t=db.d[dist15],D=galIndex15===46?t.distance:a.Dist;
 let pretty=k=>k.replace(/^NGC0*/,'NGC ').replace(/^MESSIER0*/,'M').replace(/^UGC0*/,'UGC ');
 let ptext=v=>v==null?'—':fmt(v,3)+' Mpc';
 tab(nav15()+`<div class=ey>Local volume · 869 galaxies · Galactic coordinates</div><h2>Our neighboring galaxies</h2>
 <div class=row><select aria-label="Galaxy" id=gal15></select><select aria-label="Map radius" id=range15></select><select aria-label="Color by" id=paint15></select></div>${scopeCanvas('vol15',940,790)}
 <div class=row>${button14('NGC 300','volGo15(46)')+button14('NGC 55','volGo15(10)')+button14('Andromeda','volGo15(31)')+button14('M74','volGo15(67)')+button14('Reset tilt','az15=.53;el15=.49;volumeView15()')}</div>
 <p>Drag to rotate about the chosen galaxy. Tap a galaxy to center it. Rings lie parallel to the Galactic plane. Marker size follows K-band luminosity. ${ paint15===0?'Orange indicates a positive tidal index. Blue indicates a nonpositive index.':'Orange indicates recession and blue indicates approach in the Local Group frame.'} Gray indicates missing data.</p>
 <p>The gold line follows the catalog’s strongest tidal neighbor. The closest galaxy in 3D can be a different one. Lines are model associations. Some distances come from velocities or group membership.</p>`,
 `<div class=ey>Updated Nearby Galaxy Catalog · 2013</div><h2>${pretty(a.Name)}</h2>`+stat('Catalog distance',ptext(a.Dist))+stat('Distance method code',a.f_Dist||'—')+stat('Approx. light travel',fmt(D*3.261564,3)+' Myr')+stat('RA / Dec',fmt(a.ra,4)+'° / '+fmt(a.dec,4)+'°')+stat('Local Group velocity',a.Vlg==null?'—':a.Vlg+' km/s')+stat('Rotation amplitude',a.vAmp==null?'—':a.vAmp+' km/s')+stat('log₁₀ mass inside optical radius',fmt(a.M26))+
 stat('log₁₀ atomic H mass',(a.l_MHI||'')+fmt(a.MHI))+stat('Tidal index Θ₁',fmt(a.Ti1,1))+
 (a.lv_key?stat('Other catalog · '+a.lv_key,ptext(a.lv_mpc)):'')+
 `<p>Masses use solar units. The optical-radius mass is a dynamical estimate. It includes ordinary matter. The H I mass traces neutral atomic hydrogen.</p><div class=row><button id=skyV15>Place in One sky ↗</button>${a.curve?button14('Rotation curve ↗',"rotationAt('"+a.Name+"')"):''}${a.index===67?button14('Webb dust ↗','openField(45)'):''}</div>
 <h3>Catalog neighbors</h3>${stat('Closest · '+pretty(n.Name),ptext(a.near_sep))}${stat('Tidal · '+pretty(a.MD||'—'),ptext(a.main_sep))}
 <div class=row>${button14('Visit closest','volGo15('+a.near_id+')')+(b?button14('Tidal neighbor','volGo15('+a.main_id+')'):'')}</div>
 ${[46,10].includes(a.index)?`<h3>NGC 300 and NGC 55</h3><p>Change the distance to NGC 300 while keeping NGC 55 at 2.13 Mpc. The map moves NGC 300. The catalog rows above stay fixed.</p><select id=dd15 aria-label="Distance to NGC 300"></select>${stat('Sky angle',fmt(t.angle)+'°')+stat('Trial separation',fmt(t.separation*1000,1)+' kpc')+stat('Relative tidal strength',fmt(t.tidal_ratio,3)+'×')}<p>At fixed mass, the differential gravitational pull scales as 1 / distance³. This compares the trial with the catalog pair. It cannot tell us whether the pair is bound.</p><button onclick="openField(52)">Inside NGC 300 ↗</button>`:''}
 <p><a href="https://doi.org/10.1088/0004-6256/145/4/101">Catalog and method codes ↗</a></p>`);
 chooser14('gal15',db.g.map(r=>[r.index,pretty(r.Name)]).sort((a,b)=>a[1].localeCompare(b[1],undefined,{numeric:true})),galIndex15,v=>volGo15(+v));
 chooser14('range15',[.5,1,3,6,12,30].map(r=>[r,r+' Mpc']),span15,v=>{span15=+v;volumeView15()});
 chooser14('paint15',[[0,'Tides'],[1,'Velocity']],paint15,v=>{paint15=+v;volumeView15()});
 if($('dd15'))distanceMenu15(volumeView15);
 $('skyV15').onclick=()=>skymark15(pretty(a.Name),a.ra,a.dec,D,51);
 let {g,cv,line,say,dot}=tenPlot('vol15'),hold,raf=0,picks=[];
 let points15=db.g.map(r=>{let f=r.index===46?t.distance/r.Dist:1;let xyz=['x','y','z'].map(k=>(r[k]*f-a[k]*D/a.Dist)/span15);return {r,xyz,n:Math.hypot(...xyz)}}).filter(u=>u.n<=1);
 function draw(){
  raf=0;if(!cv.isConnected)return;let A=cos(az15),B=sin(az15),C=cos(el15),E=sin(el15),S=340;
  const pt=([x,y,z])=>[470+S*(A*x-B*y),395-S*((A*y+B*x)*E+z*C),(A*y+B*x)*C-z*E];
  g.fillStyle='#040915';g.fillRect(0,0,940,790);glow13(g,470,395,356,'#18345b');
  for(let i=1;i<=4;i++){g.beginPath();g.ellipse(470,395,S*i/4,Math.max(.2,Math.abs(S*i/4*E)),0,0,pi*2);g.strokeStyle='#334961';g.lineWidth=1.4;g.stroke()}
  let pts=points15.map(o=>({...o,p:pt(o.xyz)})).sort((a,b)=>b.p[2]-a.p[2]);
  let [xx,yy]=pt(['x','y','z'].map(k=>-a[k]*D/a.Dist/span15));
  if(D<=span15){line(xx-12,yy,xx+12,yy,'white',2);line(xx,yy-12,xx,yy+12,'white',2);say('Earth',xx+12,yy-15,'#fff',20)}
  for(let {r,p:[x,y]} of pts)if(r.index===a.main_id||r.main_id===a.index)line(470,395,x,y,r.index===a.main_id?'#ffbe72':'#98b1cd50',r.index===a.main_id?3:1.3);
  picks=[];let labels=[];
  for(let {p:[x,y,z],r} of pts){
   let v=paint15?r.Vlg:r.Ti1,c=v==null?'#8691a3':v>0?'#ffb378':'#77caff',size=clamp(2.4+((r.KLum||6)-5)*1.27,2,11);
   if(size>6)glow13(g,x,y,size*3.8,c);g.globalAlpha=clamp(.83-z*.41,.36,1);dot(x,y,c,size);g.globalAlpha=1;
   picks.push([x,y,r.index]);if(r===a||r===b||r===n||r.KLum>9.25)labels.push({x,y,r})
  }
  let taken=[];for(let {x,y,r} of labels.sort((m,l)=>(l.r===a?50:l.r===b?30:l.r.KLum)-(m.r===a?50:m.r===b?30:m.r.KLum))){
   if(taken.length>9)break;let s=pretty(r.Name),u=clamp(x+18,10,915-s.length*13),v=y-14;
   if(taken.some(([i,j])=>Math.abs(i-u)<165&&Math.abs(j-v)<36))continue;taken.push([u,v]);g.font='23px system-ui';g.strokeStyle='#030810';g.lineWidth=6;g.strokeText(s,u,v);say(s,u,v,r===a?aqua15:'#dae4ff',23)
  }
  crosshair13(g,470,395,16,aqua15);say(pts.length+' galaxies in view',24,43,cool15,24);say('Ring step  '+span15/4+' Mpc',24,756,cool15,23)
 }
 cv.style.touchAction='none';cv.onpointerdown=e=>{hold=[e.clientX,e.clientY,az15,el15];cv.setPointerCapture(e.pointerId)};
 cv.onpointermove=e=>{if(!hold)return;az15=hold[2]+(e.clientX-hold[0])*.009;el15=clamp(hold[3]+(e.clientY-hold[1])*.009,-1.56,1.56);if(!raf)raf=requestAnimationFrame(draw)};
 cv.onpointerup=e=>{if(hold&&Math.hypot(e.clientX-hold[0],e.clientY-hold[1])<6){let b=cv.getBoundingClientRect(),x=(e.clientX-b.left)*940/b.width,y=(e.clientY-b.top)*790/b.height,d=30,id;
 for(let [i,j,k] of picks){let h=Math.hypot(i-x,j-y);if(h<d){d=h;id=k}}if(id!=null)volGo15(id)}hold=null};cv.onpointercancel=()=>hold=null;draw()
}
function clip15(src,l){return `<div><img src="${src}" alt="${l}"><small>${l}</small></div>`}
function ulxView15(){
 let u=loadU15(),items=u.optical_test.filter(r=>r.filter===fil15&&r.radius===.16),base=fil15==='hst'?0:3;
 let bands=['F158','F184','F277W','F360M'],k='u'+ap15;
 tab(nav15()+`<div class=ey>Sculptor · NGC 300 · ULX-1</div><h2>One star fades into the crowd</h2>
 <p>Follow the light at a neutron-star binary from Hubble to Webb and Roman. Each panel covers the same 2″ field, north up and east left.</p>
 <div class=row>${button14('Hubble F606W',"fil15='hst';ulxView15()",base===0)+button14('Hubble F814W',"fil15='red';ulxView15()",base===3)}</div>
 <div class=tiles15>${['Jul 2014','May 21, 2026','May 30, 2026'].map((s,i)=>clip15(u.images[base+i],s)).join('')}</div>
 <p>One brightness scale for both Hubble filters and all three dates.</p>
 <h3>Webb spectra turned into images</h3>
 <div class="tiles15 four15">${['G140H','G235H','G395H','MIRI Ch 1A'].map((s,i)=>clip15(u.images[11+i],s)).join('')}</div>
 <h3>Roman · November 5, 2026</h3>
 <div class=tiles15>${['F062','F158','F184'].map((s,i)=>clip15(u.images[6+i],s)).join('')}</div>
 <div class="tiles15 two15">${clip15(u.images[9],'Webb F277W · Nov 2025')+clip15(u.images[10],'Webb F360M · Nov 2026')}</div>
 <p>Infrared panels use individual stretches for structure. The spectral images center on their own light peaks. Use the graph for brightness comparisons.</p>
 <div class=row><button onclick="volGo15(46)">Host galaxy ↗</button><button onclick="colorIndex15=1;openField(53)">Roman color ↗</button><button onclick="openField(54)">Nearby changes ↗</button></div>`,
 `<div class=ey>F${base?'814W':'606W'} · 0.16″ radius</div><h2>${fmt(2/(items[0].normalized+items[1].normalized),1)}× fainter</h2>`+
 stat('May 21 / July 2014',fmt(items[0].normalized*100,2)+'%')+stat('May 30 / July 2014',fmt(items[1].normalized*100,2)+'%')+stat('Comparison sources',items[0].n)+
 `<p>Each ratio is divided by the median field ratio for that visit. The aperture includes unresolved light. Hubble confirms substantial fading in two filters.</p>
 <h3>The infrared spectrum</h3><select id=ap15 aria-label="Infrared aperture"></select>${scopeCanvas('spec15',780,502)}
 <p>Colored traces show Webb on 19 November 2024. Gold points show later images. Both axes are logarithmic. The dates and instruments differ.</p>
 <div class=t15><b>Band</b><b>2024</b><b>Later</b><b>Ratio</b>${u.ulx_compare.map(o=>`<span>${o.band}</span><span>${fmt(o[k],1)}</span><span>${fmt(o['new'+k],1)}</span><span>${fmt(o['ratio'+k],2)}×</span>`).join('')}</div>
 <p>Values are aperture flux densities in μJy. Webb spectra were averaged through approximate filter responses. Optical blurring, different sampling and nearby stars affect the ratios. Vary the aperture to test stability. These data alone cannot establish an infrared recovery.</p>
 <details><summary>Three Roman exposures per infrared filter</summary><div class=tiles15>${u.repeats.map((v,i)=>clip15(v,bands[Math.floor(i/3)]+' · '+[1,4,7][i%3])).join('')}</div></details>
 <p>The paper describes a dust-obscured donor. We use dates from the actual FITS headers. <a href="https://academic.oup.com/mnras/article/550/2/stag1077/8704118">Published interpretation ↗</a></p>
 <button onclick="skymark15('NGC 300 ULX-1',13.77030676,-37.69549223,vDist15(),52)">Place in One sky ↗</button>`);
 chooser14('ap15',[16,22,30].map(n=>[n,(n/100)+'″ radius']),ap15,v=>{ap15=+v;ulxView15()});
 let {g,line,dot,say}=tenPlot('spec15'),x=l=>90+Math.log(l/.93)*346,y=m=>415-Math.log10(m/.4)*139;
 for(let i of [1,2,3,4,5]){line(x(i),34,x(i),416);say(i+'',x(i)-6,451,cool15,23)}
 for(let i of [1,3,10,30,100]){line(90,y(i),742,y(i));say(i+'',24,y(i)+6,cool15,23)}
 say('μJy',18,42,aqua15);say('Wavelength · μm',320,487,cool15,23);
 g.save();g.beginPath();g.rect(90,21,655,395);g.clip();
 let prev;for(let o of u.ifu_bins){let c=[aqua15,'#b7b2ff','#77bcf8','#f1a9dd'][o.id];if(prev&&prev.id===o.id&&o.um-prev.um<.035&&prev[k]>0&&o[k]>0)line(x(prev.um),y(prev[k]),x(o.um),y(o[k]),c,3);prev=o}
 u.ulx_compare.forEach((o,i)=>{let X=x([1.58,1.84,2.77,3.6][i]);dot(X,y(o['new'+k]),amber15,8);crosshair13(g,X,y(o[k]),8,'#fff')});g.restore()
}
function starsView15(){
 if(!starCache15){let a=load('stars15'),b=load('reds15');starCache15={s:rowObjects(a.stars),r:rowObjects(b.rows),imgs:b.images}}
 let {s,r,imgs}=starCache15,v=s[colorIndex15-1],ix=r.findIndex(o=>o.id===v.id),o=r[ix],ra=13.77025+v.e/3600/cos(-37.695472*rad),dec=-37.69547222+v.n/3600;
 tab(nav15()+`<div class=ey>Roman WFI · 33,270 matched detections</div><h2>What else is this red?</h2>
 <p>Select a point to follow its position and infrared color. The list ranks ten red sources within half a magnitude of ULX-1 in F158.</p>
 <div class=row><select id=redPick15 aria-label="Red sources"></select>${button14('ULX-1','colorIndex15=1;starsView15()')}</div>
 ${scopeCanvas('colors15',904,545)}<p>Brighter sources are higher. Redder sources are farther right. The gold lines mark the brightness range used for the ranking.</p>
 ${scopeCanvas('skyStars15',904,580)}<p>Source positions relative to the catalog search center. North is up. Colors encode F158 − F184. The cross marks your selection.</p>`,
 `<div class=ey>NGC 300 field · local ID ${v.id}</div><h2>${v.id===1?'ULX-1 position':ix>=0?'Red source '+(ix+1):'Field source'}</h2>`+
 stat('RA / Dec',fmt(ra,6)+'° / '+fmt(dec,6)+'°')+stat('F158 − F184',fmt(v.color,3)+' ± '+fmt(v.colorerr,3))+stat('F158 AB magnitude',fmt(v.mag,3))+['f062','f158','f184'].map(k=>stat(k.toUpperCase(),v[k]==null?'No secure match':fmt(v[k]/1000,3)+' μJy')).join('')+
 (o&&imgs[ix]?`<h3>Webb · F360M</h3><img class=redImg15 src="${imgs[ix]}" alt="4 arcsecond Webb infrared field">`+stat('Local peak offset',fmt(o.peak_sep,3)+'″')+stat('0.22″ aperture',fmt(o.ujy,1)+' μJy')+`<p>November 30, 2026 · 4″ square. Each image has its own contrast. Peak offsets use the original image coordinates. Nearby sources can blend.</p>`:'<p>Webb cutouts are stored for the ten ranked objects.</p>')+
 `<div id=ident15></div><h3>How unusual is the color?</h3><p>ULX-1 ranks fifth reddest among 7,179 pairs with color errors under 0.1 mag in this brightness range. A red color can also come from dusty stars, gas emission, background galaxies or blends.</p>
 <p>There are 13,918 matches in all three filters. Shifting one infrared catalog by 2″ or 5″ gave 484–564 matches in 24 trials. This checks crowding across the field.</p>
 <div class=row><button onclick="openField(52)">ULX-1 history ↗</button><button onclick="volGo15(46)">Host neighborhood ↗</button></div>`);
 {let tags=load('matches15')[v.id]||[];if(tags.length)html('ident15','<h3>Earlier catalog positions</h3>'+tags.map(t=>stat('<a href="https://vizier.cds.unistra.fr/viz-bin/VizieR?-source='+t[0]+'">'+t[0]+'</a>',t[1]+'″')).join('')+tags.filter(t=>t[2]).map(t=>stat(t[2]+' · model label',t[3]||'—')).join('')+'<p>Model labels are predictions from published photometry. Candidate counterparts are matched by position. Several catalogs can share one observation.</p>')}
 chooser14('redPick15',[[0,'Choose ranked source'],...r.map((x,i)=>[x.id,(i+1)+' · '+(x.id===1?'ULX-1':'ID '+x.id)])],ix<0?0:v.id,n=>{if(+n){colorIndex15=+n;starsView15()}});
 let L=tenPlot('colors15'),M=tenPlot('skyStars15'),xc=c=>91+700*(c+.35)/1.5,yc=m=>53+(m-16)*42,pts=[],pos=[];
 for(let x of [-.3,0,.3,.6,.9,1.2]){L.line(xc(x),34,xc(x),451);L.say(x+'',xc(x)-9,482,cool15,22)}
 for(let y of [16,18,20,22,24]){L.line(80,yc(y),853,yc(y));L.say(y,27,yc(y)+6,cool15)}
 for(let m of [20.5705,21.5705])L.line(81,yc(m),853,yc(m),'#dbad6399',2);
 L.say('F158 − F184  /  mag',349,527,cool15,22);L.say('F158',20,28,'#fff',20);
 let ex=s.reduce((t,a)=>Math.max(t,Math.abs(a.e)),1),ny=Math.max(...s.map(a=>Math.abs(a.n))),sc=Math.min(413/ex,252/ny);
 for(let b of s){
  let x=xc(b.color),y=yc(b.mag),i=452-b.e*sc,j=282-b.n*sc,col=b.color>.42?'#ff9b5e':b.color>.18?'#ffd094':'#a3d7fe';
  if(x>77&&x<875&&y>32&&y<451){L.g.fillStyle=col;L.g.globalAlpha=.29;L.g.fillRect(x,y,2.5,2.5);pts.push([x,y,b.id])}
  M.g.fillStyle=col;M.g.globalAlpha=b.color>.42?.97:.42;let size=clamp(23-b.mag,1.3,4);M.g.fillRect(i,j,size,size);pos.push([i,j,b.id])
 }
 L.g.globalAlpha=M.g.globalAlpha=1;
 for(let p of r){let b=s[p.id-1];L.dot(xc(b.color),yc(b.mag),amber15,5)}
 for(let [p,x,y] of [[L,clamp(xc(v.color),80,870),clamp(yc(v.mag),32,452)],[M,452-v.e*sc,282-v.n*sc]]){crosshair13(p.g,x,y,14,aqua15);crosshair13(p.g,x,y,17,'white');p.line(x+17,y,x+35,y,aqua15,2)}
 M.line(31,546,31+60*sc,546,'#fff',3);M.say('1′',31,532,'#fff');
 let choose=n=>{colorIndex15=n;starsView15()};hit14(L.cv,pts,choose);hit14(M.cv,pos,choose)
}
function flicker15(){
 let stress=load('stress15')[mark15],u=loadU15(),a=u.optical_stars[mark15],im=u.clips[mark15];
 tab(nav15()+`<div class=ey>Hubble ACS · NGC 300 · 582 double matches</div><h2>Nine days between visits</h2>
 <p>These field stars have measurements in both optical filters at all three visits. They are separate from ULX-1. Tap any marked position or select a ranked change.</p>
 <div class=row><select id=choice15 aria-label="Field source"></select>${button14('Next','mark15=(mark15+1)%10;flicker15()')}</div>
 ${scopeCanvas('smallField15',780,780)}
 <p>May 21, 2026 · F606W · 40″ square · north up and east left. Gold rings mark the ten strongest coherent changes by our ranking rule.</p>`,
 `<div class=ey>Local rank ${mark15+1} · May 21 → May 30, 2026</div><h2>${fmt(a.short,2)}× in F606W</h2>`+stat('RA',fmt(a.ra,7)+'°')+stat('Dec',fmt(a.dec,7)+'°')+
 `<h3>F606W</h3><div class=tiles15>${im.slice(0,3).map((s,i)=>clip15(s,['2014','May 21','May 30'][i])).join('')}</div>
 <h3>F814W</h3><div class=tiles15>${im.slice(3).map((s,i)=>clip15(s,['2014','May 21','May 30'][i])).join('')}</div>`+
 stat('F606W · nine days',fmt(a.short,3)+'×')+stat('F814W · nine days',fmt(a.red_short,3)+'×')+stat('F606W · 2014 to May 30',fmt(a.long,3)+'×')+stat('F814W · 2014 to May 30',fmt(a.red_long,3)+'×')+
 `<p>Ratios use 0.16″ apertures and divide out the field median. The six images use a fixed stretch and show 2″ on a side. We rank the smaller absolute log change when both filters agree in direction.</p>
 <h3>Does it hold up?</h3>
 ${stat('F606W range',fmt(stress[2],3)+'–'+fmt(stress[3],3)+'×')}
 ${stat('F814W range',fmt(stress[4],3)+'–'+fmt(stress[5],3)+'×')}
 <p>15 tests per filter across three radii and five center positions. These ranges show sensitivity to the measurement choices.</p>
 ${stress[0]?`<button id=romanGo15 onclick="colorIndex15=${stress[0]};openField(53)">Roman #${stress[0]} · ${fmt(stress[1],3)}″ away ↗</button>`:'No isolated Roman pair within 0.08″.'}
 <p>312 of 582 positions matched Roman. Shifting the field 2″ gave 4–9 matches. This tests alignments across the field.</p>
 <button onclick="openField(59)">Check individual exposures ↗</button><p>These are follow-up leads. Blending, centering and detector effects can change measured flux. Three epochs cannot establish a period or the nature of the source.</p><button onclick="openField(52)">Compare with ULX-1 ↗</button>`);
 chooser14('choice15',u.clips.map((c,i)=>[i,'Rank '+(i+1)+' · '+fmt(u.optical_stars[i].short,2)+'×']),mark15,v=>{mark15=+v;flicker15()});
 let {cv,g,say}=tenPlot('smallField15'),img=new Image();
 img.onload=()=>{g.drawImage(img,0,0,780,780);let pts=[];
 for(let [i,b] of u.optical_stars.slice(0,10).entries()){
 let x=390-19.48*b.e,y=390-19.48*b.n;pts.push([x,y,i]);crosshair13(g,x,y,i===mark15?20:12,i===mark15?aqua15:amber15);if(i===mark15)say('#'+(i+1),clamp(x+20,12,715),y-15,aqua15,26)}
 hit14(cv,pts,i=>{mark15=i;flicker15()})};img.src=u.field
}
function ringsView15(){
 let a=load('rings15'),d=rowObjects(a.ring_test),z=rowObjects(a.ring_data),f=d.filter(o=>o.night===night15&&o.model===2),s=f[ring15];
 tab(nav15()+`<div class=ey>NGC 1433 · Region 462 · VLT MUSE</div><h2>Where does the absorption end?</h2>
 <div class=row>${[0,1].map(i=>button14('Nov '+(21+i)+', 2019','night15='+i+';ringsView15()',night15===i)).join('')}<select id=radial15 aria-label="Distance from star"></select></div>
 ${scopeCanvas('rings15',895,606)}
 <p>Each bar measures the fitted peak height in a ring around the star. Absorption is shown by magnitude. Tap a row to inspect the spectrum.</p>
 ${scopeCanvas('profile15',895,370)}
 <p>White is measured light and turquoise is the fitted model. The gold line marks the proposed fast component at 6575.82 Å. The vertical scale adjusts to each spectrum.</p>`,
 `<div class=ey>Five rings · two nights · three background models</div><h2>Two sources of light</h2>
 <p>From the center to the outer ring, the fitted stellar absorption weakens by a factor of ${fmt(Math.abs(f[0].absorption/f[4].absorption),0)}. Emission from gas remains strong. This spatial pattern supports a foreground contribution to the unusual catalog velocity.</p>`+
 stat('Selected ring',fmt(.4*ring15,1)+'–'+fmt(.4*ring15+.4,1)+'″')+stat('Spatial pixels',s.pixels)+stat('Stellar Hα absorption',fmt(s.absorption,2))+stat('Galaxy Hα emission',fmt(s.gas_h,2))+stat('Galaxy [N II] emission',fmt(s.gas_n,2))+
 `<h3>Is a fast component needed?</h3>`+d.filter(q=>q.night===night15&&q.ring===ring15).map(q=>stat(['Linear continuum','Curved continuum','With absorption wings'][q.model],fmt(q.broad,2))).join('')+
 `<p>These signed amplitudes test an extra broad line at the catalog prediction. Small values of either sign depend on the continuum model. We do not recover a consistent positive feature across both nights and rings.</p>
 <p>Units are 10⁻²⁰ erg/s/cm²/Å per spatial pixel. Light spills between rings. This diagnostic cannot replace a fit to the original catalog footprint.</p>
 <div class=row><button onclick="openField(50)">Original spectra ↗</button><button onclick="gal14=1;id14=462;vel14=true;openField(47)">Gas in 3D ↗</button></div>`);
 chooser14('radial15',f.map((q,i)=>[i,fmt(i*.4,1)+'–'+fmt(i*.4+.4,1)+'″']),ring15,v=>{ring15=+v;ringsView15()});
 let p=tenPlot('rings15');p.say('Stellar absorption',168,44,amber15,25);p.say('Gas emission',612,44,aqua15,25);
 for(let [i,q] of f.entries()){
  let y=111+100*i;p.g.fillStyle=i===ring15?'#233650':'#101c30';p.g.fillRect(10,y-41,875,83);
  p.say(fmt(i*.4,1)+'–'+fmt(i*.4+.4,1)+'″',22,y+8,'white',23);p.line(590,y,590+q.absorption*2.48,y,amber15,20);p.line(593,y,593+q.gas_h*5.5,y,aqua15,20);
 }
 p.cv.onclick=e=>{let b=p.cv.getBoundingClientRect();ring15=clamp(Math.round(((e.clientY-b.top)*606/b.height-111)/100),0,4);ringsView15()};
 let l=tenPlot('profile15'),pts=z.filter(o=>o.night===night15&&o.ring===ring15),m=pts.flatMap(o=>[o.fitted,o.measured]),lo=Math.min(...m),hi=Math.max(...m),Y=v=>292-244*(v-lo)/(hi-lo),X=w=>92+(w-6545)*10.3;
 for(let v of [lo,(lo+hi)/2,hi]){l.say(fmt(v,1),10,Y(v)+5,cool15,21);l.line(85,Y(v),863,Y(v))}
 for(let x of [6550,6565,6580,6595,6610])l.say(x,X(x)-20,338,cool15,23);
 l.line(X(s.wave),26,X(s.wave),302,amber15,2);
 for(let i=1;i<pts.length;i++)for(let k of ['measured','fitted'])l.line(X(pts[i-1].wave),Y(pts[i-1][k]),X(pts[i].wave),Y(pts[i][k]),k==='measured'?'#fff':aqua15,k==='measured'?2:3)
}
function lightView15(){
 let rows=clockCache15??=rowObjects(load('stars15').clock),r=rows[step15],yr=31557600;
 const how=t=>t<120?fmt(t,2)+' seconds':t<7200?fmt(t/60,2)+' minutes':t<86400?fmt(t/3600,2)+' hours':t<1e6*yr?fmt(t/yr,2)+' years':t<1e9*yr?fmt(t/yr/1e6,2)+' million years':fmt(t/yr/1e9,3)+' billion years';
 let nick=s=>({'Melotte 22':'Pleiades','Melotte 25':'Hyades','SDSS J114356.35+025954.7':'Distant quasar'}[s]||s);
 const size=v=>v<.01?fmt(v*149597870.7,2)+' km':v<20626?fmt(v,2)+' AU':fmt(v/206264.806,3)+' pc';
 tab(nav15()+`<div class=ey>From the Moon to a quasar · 20 sightlines</div><h2>The time carried by light</h2>
 <div class=row><button id=back15>‹</button><select id=dest15 aria-label="Destination"></select><button id=ahead15>›</button></div>
 ${scopeCanvas('clock15',940,865)}
 <input type=range id=step15 min=0 max=19 step=1 value="${step15}" style="width:100%" aria-label="Next sightline">
 <p>Choose a point or slide between targets. The spiral orders observations by light travel time on a logarithmic scale. Each point has its own direction in space. Stars and galaxies are shown at their catalog positions in One sky.</p>`,
 `<div class=ey>${r.family==='sun'?'Solar System · 12 Dec 2026 UTC':r.z?'Cosmological lookback':'Approximate travel time'}</div><h2>${how(r.seconds)}</h2>`+stat('Source',r.name)+stat('RA / Dec',fmt(r.ra,3)+'° / '+fmt(r.dec,3)+'°')+
 (r.z?stat('Redshift',fmt(r.z,3))+stat('Angular diameter distance',fmt(r.angular_pc/1e9,3)+' Gpc'):stat('Distance',r.family==='sun'?fmt(r.angular_pc*206264.806,6)+' AU':distance13(r.angular_pc)))+
 `<div class=row><button id=jump15>3D map ↗</button>${step15===17?button14('Inside NGC 300 ↗','openField(52)'):step15===18?button14('M74 dust ↗','openField(45)'):step15===19||step15===5?button14('Jupiter crossing ↗','openField(43)'):''}</div>
 <h3>What fits in one angle?</h3><p>Choose an angular width on the sky and compare the projected physical width at this distance.</p>
 <select id=arc15 aria-label="Angular width"></select>
 ${stat('Projected width',size(r.angular_pc*arc15))}
 ${scopeCanvas('size15',740,275)}
 <p>The reference marks show how the same angle spans different scales. A pixel, a telescope’s resolution and a physical object’s size are distinct quantities.</p>
 <h3>How the clock works</h3><p>JPL positions give the one-way planetary light time. Nearby objects use distance divided by light speed. At high redshift we use Planck18 cosmology for lookback time and angular diameter distance. The farthest point shows the epoch when the observed light left the source.</p>
 <button onclick="volGo15(46)">Explore 869 galaxies ↗</button>`);
 const set=v=>{step15=+v;lightView15()};
 chooser14('dest15',rows.map((o,i)=>[i,nick(o.name)]),step15,set);
 chooser14('arc15',[.01,.05,.1,.2,1,5].map(v=>[v,v+' arcseconds']),arc15,v=>{arc15=+v;lightView15()});
 $('step15').onchange=e=>set(e.target.value);$('back15').onclick=()=>set((step15+19)%20);$('ahead15').onclick=()=>set((step15+1)%20);
 $('jump15').onclick=()=>{if(step15===18)return enter13('phangs',0);if(r.name==='Moon')return openField(12);level(({sun:0,near:1,disc:2,group:3,deep:5})[r.family],r.name)};
 let {g,cv,say,line,dot}=tenPlot('clock15');
 glow13(g,470,420,400,'#132c52');
 const point=t=>{let s=72+t*290,q=t*8.2-.85;return [470+s*cos(q),419+s*sin(q)]};
 let T=t=>Math.log10(t)/Math.log10(rows.at(-1).seconds);
 for(let i=1;i<=510;i++)line(...point((i-1)/510),...point(i/510),i/510<=T(r.seconds)?'#59a69d':'#334865',3);
 let pts=[],labels=[];
 for(let [i,b] of rows.entries()){
 let [x,y]=point(T(b.seconds)),c=i===step15?'#ffffff':i<9?amber15:i<15?aqua15:'#c4afff';let dx=i<9?(i%3-1)*12:0;
 if(i<9){let j=i===0?0:i-1,xx=80+96*i,yy=778;line(x,y,x+dx,y+dx,'#406687');dot(x,y,c,4);x=xx;y=yy;
 say(['Luna','Ven','Sun','Mars','Mer','Jup','Sat','Ura','Nep'][i],x-22,830,c,20)}
 glow13(g,x,y,33,c);dot(x,y,c,8);if(i===step15)crosshair13(g,x,y,17,c);pts.push([x,y,i]);if(i>=9)labels.push([i,x,y,c])
 }
 for(let [i,x,y,c] of labels.sort((a,b)=>Number(b[0]===step15)-Number(a[0]===step15))){
 let name=nick(rows[i].name),xx=clamp(x+17,12,916-name.length*13),yy=clamp(y+(i%2?30:-18),46,721);
 g.font='22px system-ui';g.lineWidth=7;g.strokeStyle='#061122';g.strokeText(name,xx,yy);say(name,xx,yy,c,22)
 }
 say(nick(r.name),28,50,'#fff',31);say(how(r.seconds),28,87,aqua15,25);say('Solar System detail',32,736,cool15,21);
 hit14(cv,pts,set);
 let z=tenPlot('size15');
 for(let [i,k] of [5,9,12,step15].entries()){
 let q=rows[k],v=q.angular_pc*arc15,c=i===3?aqua15:cool15;z.say(nick(q.name),18,44+i*61,c,23);z.say(size(v),411,44+i*61,c,23);z.line(20,60+i*61,20+clamp((Math.log10(v)+11)*34,6,684),60+i*61,c,3)}
}
