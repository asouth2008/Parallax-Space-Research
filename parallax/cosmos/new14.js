let band14='F106',ring14=7,ref14='core',shot14=0,depth14=17.7,gal14=0,id14=310,layer14='HA6562_VEL',field14='inR',blur14=1,gasCache14,site14=9,when14=98,zoom14=1;
function visit14(){custom13={family:'phangs',name:'SN 2026ahvu',ra:55.48129583,dec:-47.22760833,pc:depth14*1e6,host:true};openField(42)}
function chooser14(id,a,k,change){let e=$(id);e.innerHTML=a.map(([v,s])=>opt(v,s)).join('');e.value=k;e.onchange=()=>change(e.value)}
function button14(label,ev,on=false){return `<button class="${on?'on':''}" onclick="${ev}">${label}</button>`}
function rise14(){
 const db=load('rise14'),s=rowObjects(db.summary),w=rowObjects(db.wings).filter(r=>r.inner===ring14&&r.center===ref14),inputs=rowObjects(db.inputs),d=s.find(r=>r.inner===ring14&&r.center===ref14&&r.band===band14),j=inputs.findIndex(x=>x.band===band14)+shot14*2;
 const ims=[j,j+1,18],t=inputs[j+1].utc.slice(8,10),dpc=depth14*1e6/206264.806;
 tab(nav13()+`<div class=ey>Roman WFI · NGC 1433 · 2026</div><h2>Eleven days of a supernova</h2><p>SN 2026ahvu brightens between visits. The detector saturates near the center. The surrounding light still carries a measurable signal.</p>
 <div class=row>${['F106','F158','F213'].map(k=>button14(k,"band14='"+k+"';rise14()",k===band14)).join('')}<select id=frame14 aria-label="Exposure"></select></div>
 <div class=duo14>${ims.slice(0,2).map(i=>`<div><img src="${db.snap[i]}" alt="Roman ${inputs[i].utc}"><strong>Nov ${inputs[i].utc.slice(8,10)} · ${inputs[i].utc.slice(11,16)}</strong><p>${w[i].saturated} saturated pixels within 5 px</p></div>`).join('')}</div>
 <p>UTC · 7.2″ square · north up, east left. Matched display stretch after local background removal. Dark centers mark missing or flagged core data. The calculations use native pixels.</p>
 <div class=row><select id=ann14 aria-label="Measurement ring"></select><select id=cen14 aria-label="Ring center"></select></div>${scopeCanvas('wing14',900,328)}
 <p>Each mark is an exposure. Open circles mark November 5. Solid dots mark November 16–17. Each band is divided by its own early median.</p>`,
 `<div class=ey>Type Ia · ${band14} · Nov 5 to ${t}</div><h2>${fmt(d.ratio,2)}× brighter wings</h2>`+stat('Early · MJy/sr',fmt(d.early,3))+stat('Late · MJy/sr',fmt(d.late,3))+stat('All nine late / early pairs',fmt(d.low)+'–'+fmt(d.high)+'×')+stat('Matched field pairs',d.controls)+stat('Field median ratio',fmt(d.ref50,3))+stat('Field 16th–84th percentile',fmt(d.ref16,3)+'–'+fmt(d.ref84,3))+stat('Minimum usable ring',fmt(d.min_fraction*100,1)+'%')+
 `<p>The ring measures mean surface brightness above a local background. Saturation, changing image shape and structured galaxy light limit the conversion to total flux. Field pairs can repeat across exposures.</p>
 <h3>Webb before the explosion</h3><div class=webb14><img src="${db.snap[18]}" alt="Webb image centered at transient position"><div>19 January 2023<br>MIRI · F770W<p>Same sky area. A different wavelength and stretch show the local dust structure.</p></div></div>
 <p>The nearest clean MUSE nebula center is 3.73″ away. Pick a published distance to see how it changes the scale.</p><select id=dist14 aria-label="Distance model"></select>`+stat('Projected offset',fmt(3.726873*dpc,0)+' pc')+stat('Approx. light time',fmt(depth14*3.26156,1)+' million years')+
 `<p>NGC 1433 has conflicting distance estimates. The preliminary light curve fit is selected initially. Proximity alone cannot identify the progenitor.</p><div class=row><button onclick="gal14=1;id14=1149;zoom14=1;openField(47)">Host gas ↗</button><button id=snSky14 onclick="visit14()">Place in One sky ↗</button></div>
 <p><a href="https://www.wis-tns.org/object/2026ahvu">Transient record ↗</a> · <a href="https://arxiv.org/abs/2611.21342">Distance estimates ↗</a></p>`);
 chooser14('frame14',[[0,'Exposure 1'],[1,'Exposure 3'],[2,'Exposure 5']],shot14,v=>{shot14=+v;rise14()});
 chooser14('ann14',[5,7,9].map(k=>[k,k+'–16 pixels']),ring14,v=>{ring14=+v;rise14()});
 chooser14('cen14',[['core','Core estimate'],['tns','Catalog position']],ref14,v=>{ref14=v;rise14()});
 chooser14('dist14',[[17.7,'17.7 Mpc · ATLAS fit'],[9.1,'9.1 Mpc · red giants'],[18.94,'18.94 Mpc · planetary nebulae']],depth14,v=>{depth14=+v;rise14()});
 let {line,say,dot,g}=tenPlot('wing14'),X=x=>124+120*x;
 for(let i=0;i<=6;i++){line(X(i),26,X(i),267,i===1?'#728496':'#26374e');say(i+'×',X(i)-13,305,'#9ab6ce',25)}
 for(let [i,b] of ['F106','F158','F213'].entries()){
 let p=s.find(r=>r.band===b&&r.inner===ring14&&r.center===ref14),y=63+i*85,c=b===band14?'#74efe0':'#92a7c2';
 say(b,21,y+9,c,28);line(X(1),y,X(p.ratio),y,c,3);
 for(let [k,m] of w.filter(r=>r.band===b).entries()){let u=X(m.wing/p.early),v=y+19*(Math.floor(k/2)-1);if(k%2)dot(u,v,c,7);else crosshair13(g,u,v,7,c)}
 }
}
function data14(){
 if(!gasCache14){let a=load('gas14');gasCache14={gal:[rowObjects(a.NGC0628),rowObjects(a.NGC1433)],links:rowObjects(a.links),test:rowObjects(a.test),dots:rowObjects(a.dots),imgs:[]}}
 return gasCache14
}
function pickPeak14(p){let l=data14().links.find(x=>x.peak===p);gal14=0;id14=+l.source_id.split('_')[1];zoom14=1;openField(47)}
function hit14(cv,pts,fn){
 cv.onclick=e=>{let b=cv.getBoundingClientRect(),x=(e.clientX-b.left)*cv.width/b.width,y=(e.clientY-b.top)*cv.height/b.height,dist=36,p;
 for(let [i,j,z] of pts){let d=Math.hypot(x-i,y-j);if(d<dist){p=z;dist=d}}if(p!=null)fn(p)}
}
function nebula14(){
 let db=data14(),rows=db.gal[gal14],a=rows.find(r=>r.REGION_ID===id14)||rows[0],gname=gal14?'NGC1433':'NGC0628',link=gal14?null:db.links.find(x=>x.source_id===gname+'_'+a.REGION_ID&&x.sep<=1);
 let fields={HA6562_VEL:['Hα velocity',gal14?-120:-35,gal14?120:35,'km/s'],logL:['Hα luminosity',36,39,'log erg/s'],LOGU:['Ionization',-4.5,-2.7,'log U'],MET_SCAL:['Oxygen',8.38,8.62,'12 + log O/H'],AV:['Attenuation',0,2,'mag'],off:['Webb alone',0,1,'']};
 let [title,lo,hi,unit]=fields[layer14],has=layer14!=='off',ratio=(k,v)=>a[k]>0&&a[v]>0?fmt(a[k]/a[v],3):'—';
 tab(nav13()+`<div class=ey>Webb MIRI × VLT MUSE</div><h2>Gas in motion</h2><div class=row>${['M74','NGC 1433'].map((n,i)=>button14(n,'gal14='+i+';id14='+(i?1149:310)+';zoom14=1;nebula14()',i===gal14)).join('')}${button14(vel14?'Image':'3D velocities','vel14=!vel14;nebula14()',vel14)}${vel14?'':`<select id=gasField14 aria-label="Gas property"></select>${button14(zoom14===1?'Zoom 3×':'Full field','zoom14=4-zoom14;nebula14()')}`}</div>
 ${vel14?scopeCanvas('cube14',900,815)+`<p>Drag to rotate. Tap a point to select a region. Two axes show position on the sky. Height and color encode Hα velocity relative to the galaxy. The grid marks zero velocity. The display clips at ±${gal14?130:40} km/s. Point size scales with Hα luminosity.</p>`:`${scopeCanvas('gasMap14' ,900,gal14?850:1080)}
 ${has?`<div class=scale14></div><div class=line><small>${lo}</small><strong>${title} · ${unit}</strong><small>${hi}</small></div>`:''}
 <p>Tap a nebula to read its spectrum measurements. North is up. Color shows the selected quantity within the scale limits. A circle marks the selected region.${gal14?' The gold cross marks SN 2026ahvu.':' The background combines 7.7, 11.3 and 21 μm.'}</p>`}
 <div class=row><button id=regionSky14 onclick="inSpace14()">Region in One sky ↗</button>${gal14?button14('Roman visits ↗','openField(46)')+button14('Supernova in 3D ↗','visit14()'):button14('Dust and gas ↗','openField(48)')+button14('M74 in 3D ↗',"enter13('phangs',0)")}${button14('Galaxy rotation ↗','openField(8)')}</div>`,
 `<div class=ey>${fmt(rows.length,0)} clean regions · ${rows.filter(r=>r.sf).length} classified as star forming by all three tests</div><h2>${gal14?'NGC 1433':'M74'} · region ${a.REGION_ID}</h2><div class=row><input id=rid14 type=number aria-label="Region number" value="${a.REGION_ID}" style="width:100px"><button id=look14>Find region</button><button id=next14>Next</button></div><small id=msg14></small>`+
 stat('RA / Dec',fmt(a.RAJ2000,5)+'° / '+fmt(a.DECJ2000,5)+'°')+stat('Hα · km/s',fmt(a.HA6562_VEL,1)+' ± '+fmt(a.HA6562_VEL_ERR,1))+stat('Hα · log erg/s',fmt(a.logL))+stat('Ionization · log U',fmt(a.LOGU))+stat('Oxygen · 12 + log O/H',fmt(a.MET_SCAL,3))+stat('Attenuation · mag',fmt(a.AV))+stat('Three star formation tests',a.sf?'All agree':'Mixed or incomplete')+
 (gal14?stat('SN offset',fmt(a.sn_sep,2)+'″')+stat('Projected at '+depth14+' Mpc',fmt(a.sn_sep*depth14*4.84814,0)+' pc'):link?stat('Infrared peak #'+link.peak,fmt(link.sep)+'″')+button14('Inspect peak '+link.peak+' ↗','whPeak='+link.peak+';openField(45)'):'<p>No selected infrared peak within 1″ matched to this region.</p>')+
 `<h3>Check the velocity</h3>`+stat('[N II] · km/s',fmt(a.NII6583_VEL,1))+stat('[O III] · km/s',fmt(a.OIII5006_VEL,1))+stat('Hα dispersion · km/s',fmt(a.HA6562_SIGMA,1))+stat('12 neighbors · median Hα',fmt(a.local_v,1)+' km/s')+stat('Neighborhood radius',fmt(a.radius12)+'″')+`<p>Line fits can disagree in blended or noisy spectra. Check each line before interpreting gas motion.</p><button id=flag14 onclick="gal14=1;id14=462;zoom14=3;vel14=false;layer14='HA6562_VEL';nebula14()">Inspect region 462 ↗</button>${gal14&&[462,649,773].includes(id14)?`<div class=flag14><h3>Possible foreground overlap</h3><button onclick="openField(56)">Five rings ↗</button><button onclick="openField(50)">Inspect both spectra ↗</button><p>${id14===462?'A Gaia star lies 0.166″ from this nebula center. Its proper motion is 7.52 mas/yr. Hydrogen and nitrogen velocities differ by 404.3 km/s, the largest gap among 4,488 regions with both fluxes above five times their errors. The nitrogen velocity agrees much better with neighboring hydrogen.':'A Gaia star with significant proper motion lies '+(id14===649?'0.453″':'0.135″')+' from this region.'}</p><p>Three of 1,717 regions in this field fall within 1″ of the selected Gaia stars. Position shifts give zero to three matches. A chance alignment remains possible.</p></div>`:''}<h3>Observed emission lines</h3>`+stat('Hα / Hβ',ratio('HA6562_FLUX','HB4861_FLUX'))+stat('[O III] / Hβ',ratio('OIII5006_FLUX','HB4861_FLUX'))+stat('[N II] / Hα',ratio('NII6583_FLUX','HA6562_FLUX'))+stat('[S II] 6716 / 6730',ratio('SII6716_FLUX','SII6730_FLUX'))+
 `<p>Velocities trace gas along our line of sight relative to the galaxy. Rotation, inclination and local flows overlap. A mass model would need to separate them.</p><p>Hα luminosity includes an attenuation correction. Oxygen and ionization are estimates from line calibrations. Missing values stay blank or show a dash. Positive line fluxes can still be noisy.</p><a href="https://www.eso.org/qi/catalog/show/436">PHANGS–MUSE catalog ↗</a>`);
 if(!vel14)chooser14('gasField14',Object.keys(fields).map(k=>[k,fields[k][0]]),layer14,v=>{layer14=v;nebula14()});
 $('look14').onclick=()=>{let j=+ $('rid14').value;if(rows.some(x=>x.REGION_ID===j)){id14=j;nebula14()}else txt('msg14','No clean region with that number.')};
 $('next14').onclick=()=>{id14=rows[(rows.indexOf(a)+1)%rows.length].REGION_ID;nebula14()};
 if(vel14)return cube14(rows,a);let {cv,g,dot,line,say}=tenPlot('gasMap14'),H=cv.height,pts=[];
 if(!db.imgs[gal14]){let t=load(gal14?'host14':'whorl13'),img=new Image();img.src=gal14?t.image:t.images[0];db.imgs[gal14]={img,w:t.width,h:t.height,x:t.x,y:t.y}}
 let {img,w,h,x,y}=db.imgs[gal14],scale=Math.min(900/Math.max(w,gal14?2820:2350),H/(h+200))*zoom14,cx=zoom14>1?a.x:(gal14?1375:950),cy=zoom14>1?a.y:(gal14?1300:1160);
 let pos=(x,y)=>[450+(x-cx)*scale,H/2-(y-cy)*scale];
 function paint(){
 if(!cv.isConnected)return;
 g.globalAlpha=has?.6:1;g.drawImage(img,...pos(0,h),scale*w,scale*h);g.globalAlpha=1;
 for(let r of rows){
 let [i,j]=pos(r.x,r.y);if(i<0||j<0||i>900||j>H)continue;
 let v=r[layer14];if(has&&v==null)continue;
 pts.push([i,j,r.REGION_ID]);if(!has)continue;
 let u=clamp((v-lo)/(hi-lo),0,1),c=u<.5?[75+322*u,160+150*u,255-70*u]:[236+38*(u-.5),235-260*(u-.5),220-310*(u-.5)];
 dot(i,j,'rgb('+c.map(Math.round).join(',')+')',zoom14===1?3.6:6)
 }
 let [i,j]=pos(a.x,a.y);if(has&&a[layer14]==null)say('Value unavailable',28,46,'#ffbd8b',26);crosshair13(g,i,j,15,'#73ffe4');crosshair13(g,i,j,18,'#061322');
 if(gal14){let [u,v]=pos(x,y);line(u-14,v,u+14,v,'#ffca6c',4);line(u,v-14,u,v+14,'#ffca6c',4)}
 let len=zoom14===1?20:10;g.fillStyle='#020912dd';g.fillRect(12,H-78,198,66);line(28,H-29,28+len*scale/.11092,H-29,'white',4);say(len+'″',28,H-43,'white',22);
 hit14(cv,pts,i=>{id14=i;nebula14()})
 }
 if(img.complete)paint();else img.onload=paint
}
function relation14(){
 let db=data14(),rows=db.dots.filter(e=>e.fwhm===blur14),a=rows.find(r=>r.peak===whPeak)||rows[0],fields={inR:'Infrared ratio',fold:'Center / ring',short:'7.7 + 11.3 μm',inf2100w:'21 μm'},k=field14,[s,u]=db.test.filter(r=>r.fwhm===blur14&&r.field===k);
 tab(nav13()+`<div class=ey>M74 · 110 matched regions</div><h2>Why does the ratio fall?</h2><p>The brightest 21 μm dust emission often accompanies strongly ionized gas. Separate the two parts of the ratio to see which one changes faster.</p>
 <div class=row><select id=obs14 aria-label="Infrared measurement"></select>${button14('Resolution '+blur14+'″','blur14=blur14===1?1.4:1;relation14()')}</div>
 ${scopeCanvas('corr14',920,675)}
 <p>Tap a point to inspect the region. Log U estimates the ratio of ionizing photon density to hydrogen density. Gold bars mark the medians in the lowest and highest quarters of log U.</p>
 <div class=row><select id=peak14 aria-label="Infrared peak"></select>${button14('Webb peak ↗','whPeak='+a.peak+';whF=blur14;openField(45)')+button14('MUSE region ↗','pickPeak14('+a.peak+')')}</div>
 ${stat('M74 peak '+a.peak+' · region '+a.source_id.split('_')[1],fmt(a.sep,3)+'″ apart')+stat('Ionization · log U',fmt(a.LOGU,3))+stat(fields[k],fmt(a[k],3))+stat('Ratio / local prediction',fmt(10**a.residual)+'×')}
 <p>The prediction fits log infrared ratio against log U, leaving out the selected patch of sky. Peaks 1 and 3 fall well below this trend at both resolutions. They are follow-up targets.</p>`,
 `<div class=ey>JWST / VLT · ${fields[k]}</div><h2>From ${fmt(s.low_U,2)} to ${fmt(s.high_U,2)}</h2><p>Median values for low and high ionization. Band intensities are in MJy/sr. The two ratios are dimensionless.</p>`+
 stat('Rank correlation',fmt(s.rho,3))+stat('Block interval · 95%',fmt(s.lo,3)+' to '+fmt(s.hi,3))+stat('Adjusted correlation',fmt(u.rho,3))+stat('Block interval · 95%',fmt(u.lo,3)+' to '+fmt(u.hi,3))+
 `<p>The adjustment accounts for Hα luminosity per pixel, estimated oxygen abundance, attenuation and galactic radius. Intervals resample 30 patches of sky to keep nearby regions together.</p>
 <h3>What the colors measure</h3><p>We divide the sum of the 7.7 and 11.3 μm intensities by the 21 μm intensity. The first two bands include emission from aromatic molecules. Hotter dust can also lower the ratio by increasing the denominator.</p>
 <h3>Testing the sky positions</h3>`+stat('Webb peaks',144)+stat('MUSE center within 1″',120)+stat('72 shifted trials','27–58 matches')+stat('Unique, star forming, valid at 1″',115)+stat('Also have log U',110)+
 `<p>The 10 μm selection favors bright regions. The filters mix line, grain and continuum emission. This association cannot establish a particular destruction mechanism.</p><a href="https://arxiv.org/abs/2405.15102">Earlier PHANGS analysis ↗</a>`);
 chooser14('peak14',rows.map(r=>[r.peak,'Peak '+r.peak]),a.peak,v=>{whPeak=+v;relation14()});
 chooser14('obs14',Object.entries(fields),k,v=>{field14=v;relation14()});
 let {g,cv,line,dot,say}=tenPlot('corr14'),pts=[],X=x=>100+(x+5.4)*270,L=r=>Math.log10(r[k]),Y=y=>566-473*(y-min)/(max-min),min=Math.floor(Math.min(...rows.map(L))*2)/2,max=Math.ceil(Math.max(...rows.map(L))*2)/2;
 say(fields[k]+' · log scale',98,49,'#c4d6ea',27);
 for(let i=0;i<=4;i++){let y=min+(max-min)*i/4;line(96,Y(y),876,Y(y));say(fmt(10**y,10**y>10?0:2),12,Y(y)+8,'#aabbd2',23)}
 for(let i=-5;i<=-2.5;i+=.5){line(X(i),90,X(i),566);say(i+'',X(i)-18,607,'#aec3df',24)}
 say('Ionization · log U',395,650,'#dae6f7',24);
 let sorted=rows.slice().sort((a,b)=>a.LOGU-b.LOGU);
 for(let r of rows){let x=X(r.LOGU),y=Y(L(r));dot(x,y,r.peak===a.peak?'#fff':'#6de3d5b8',7);pts.push([x,y,r.peak])}
 for(let [group,v] of [[sorted.slice(0,28),s.low_U],[sorted.slice(-28),s.high_U]])line(X(group[0].LOGU),Y(Math.log10(v)),X(group.at(-1).LOGU),Y(Math.log10(v)),'#ffc578',5);
 crosshair13(g,X(a.LOGU),Y(L(a)),16,'#fff');say('#'+a.peak,clamp(X(a.LOGU)+20,118,817),Y(L(a))-16,'#fff',27);
 hit14(cv,pts,p=>{whPeak=p;relation14()})
}
function local14(){
 let d=load('local14'),sites=rowObjects(d.sites),vectors=rowObjects(d.vectors),a=sites[site14],tracks=rowObjects(d.tracks).slice(site14*181,site14*181+181),pad=n=>String(n).padStart(2,'0'),time=m=>pad(4+Math.floor(Math.round(m)/60))+':'+pad(Math.round(m)%60),name=s=>({LaPalma:'La Palma',CapeTown:'Cape Town'}[s]||s);
 tab(nav13()+`<div class=ey>7 December 2027 · Earth</div><h2>Where is Jupiter above the horizon?</h2><div class=row><select id=place14 aria-label="Observer site"></select><strong id=utc14></strong></div>
 ${scopeCanvas('globe14',1000,500)}<div class=row><small style="color:#76ebdc">● Jupiter up in dark sky</small><small style="color:#ffbf82">● Up in twilight or daylight</small><small>● Below horizon</small></div>
 <input type=range min=0 max=180 step=1 id=minute14 aria-label="Minutes after 04 UTC" style="width:100%;margin-top:15px"><div class=line><small>04:00 UTC</small><small>07:00 UTC</small></div>
 <div class=row>${button14('Start window','setTime14(0)')+button14('Closest approach','setTime14('+Math.round(a.closest)+')')+button14('End window','setTime14(180)')}</div>
 ${scopeCanvas('alt14',960,345)}<p>Teal shows Jupiter’s altitude. Gold shows the Sun. The horizontal lines mark the horizon and −18° twilight boundary. The shaded interval lies inside Jupiter’s smaller projected radius.</p>`,
 `<div class=ey>JPL Horizons · ${name(a.site)}</div><h2 id=condition14></h2><div id=track14></div><h3>Local geometry · UTC</h3>`+
 stat('Possible entry',time(a.in_eq)+'–'+time(a.in_polar))+stat('Closest approach',time(a.closest)+' · '+fmt(a.separation,2)+'″')+stat('Possible exit',time(a.out_polar)+'–'+time(a.out_eq))+stat('Jupiter at closest',fmt(a.alt,1)+'°')+stat('Sun at closest',fmt(a.sun,1)+'°')+stat('Dark overlap','≈ '+a.dark_minutes+' min')+
 `<p>The sliders use one-minute samples. The contact ranges use two circular limits for Jupiter’s oblate disk. Dark overlap counts minutes inside the smaller circle with Jupiter up and the Sun below −18°.</p>
 <p>La Palma has the longest dark overlap of the ten sites. Denver misses the entire event. The distant quasar is extremely faint beside Jupiter. Glare, limb structure and local conditions complicate detection.</p><div class=row><button id=geo14>Jupiter crossing ↗</button><button onclick="level(0,'Earth')">Earth in 3D ↗</button></div>`);
 chooser14('place14',sites.map((o,i)=>[i,name(o.site)]),site14,v=>{site14=+v;when14=Math.round(sites[site14].closest);local14()});
 $('geo14').onclick=()=>{centerTime13=when14;openField(43)};
 let map=tenPlot('globe14'),{cv,g,line,dot,say}=map,im=new Image(),mask=document.createElement('canvas');mask.width=250;mask.height=125;
 let ctx=mask.getContext('2d'),imask=ctx.createImageData(250,125),coords=[];
 for(let i=0;i<125;i++)for(let j=0;j<250;j++){let l=((j+.5)/125-1)*pi,b=(.5-(i+.5)/125)*pi;coords.push([cos(l)*cos(b),sin(l)*cos(b),sin(b)])}
 function draw(){
 if(!cv.isConnected)return;
 let m=when14,r=tracks[m],v=vectors[m],sep=Math.hypot(r.east,r.north);
 $('minute14').value=m;txt('utc14',time(m)+' UTC');txt('condition14',r.altitude<=0?'Below the horizon':r.solar< -18?'Above a dark horizon':r.solar<0?'Twilight':'Daylight');
 html('track14',stat('Jupiter altitude',fmt(r.altitude,1)+'°')+stat('Solar altitude',fmt(r.solar,1)+'°')+stat('Center separation',fmt(sep)+'″')+stat('Quasar sightline',sep<r.radius*66854/71492?'Inside disk':sep>r.radius?'Outside disk':'Near limb'));
 let p=tenPlot('alt14'),X=i=>78+4.68*i,Y=y=>148-y*1.46;
 p.g.fillStyle='#1b2c44';p.g.fillRect(X(a.in_polar),10,X(a.out_polar)-X(a.in_polar),275);
 for(let y of [60,0,-18,-60]){p.line(75,Y(y),932,Y(y),y===0?'#7187a4':'#354964',2);p.say(y+'°',8,Y(y)+7,'#b9cce3',22)}
 for(let i=0;i<=180;i+=60)p.say(time(i),X(i)-32,320,'#b9cce3',23);
 for(let [k,c] of [['altitude','#6de2d3'],['solar','#ffc479']]){
 for(let i=1;i<=180;i++)p.line(X(i-1),Y(tracks[i-1][k]),X(i),Y(tracks[i][k]),c,3);
 p.dot(X(m),Y(r[k]),c,8)}
 p.line(X(m),10,X(m),286,'#e9f6ff');
 if(!im.complete||!im.naturalWidth)return;
 g.drawImage(im,0,0,1000,500);
 for(let [k,[x,y,z]] of coords.entries()){
 let up=x*v.jx+y*v.jy+z*v.jz>0,night=x*v.sx+y*v.sy+z*v.sz<-.309017;
 imask.data.set(up?(night?[0,110,114,136]:[163,78,22,122]):[3,10,28,194],k*4)}
 ctx.putImageData(imask,0,0);g.drawImage(mask,0,0,1000,500);
 let pts=[];
 for(let [i,o] of sites.entries()){let x=(o.lon+180)*1000/360,y=(90-o.lat)*500/180;pts.push([x,y,i]);dot(x,y,'#081021',11);dot(x,y,i===site14?'#ffe097':'white',7)}
 let [x,y]=pts[site14];crosshair13(g,x,y,17,'#ffe097');
 let label=name(a.site),xx=clamp(x-65,8,815);g.fillStyle='#041024eb';g.fillRect(xx,y-63,175,38);say(label,xx+8,y-36,'#ffe6a6',24);
 hit14(cv,pts,i=>{site14=i;when14=Math.round(sites[i].closest);local14()})
 }
 $('minute14').oninput=e=>{when14=+e.target.value;draw()};im.onload=draw;im.src=d.earth;draw()
}
function setTime14(v){$('minute14').value=v;$('minute14').dispatchEvent(new Event('input'))}
let tilt14=.91,angle14=-.4,vel14=false;
function inSpace14(){
 let a=data14().gal[gal14].find(t=>t.REGION_ID===id14);
 custom13={family:'phangs',name:(gal14?'NGC 1433':'M74')+' · '+id14,ra:a.RAJ2000,dec:a.DECJ2000,pc:(gal14?depth14:9.84)*1e6,neb:true,which:gal14,num:id14,speed:a.HA6562_VEL};openField(42)
}
function cube14(rows,a){
 const {cv,g,line,dot,say}=tenPlot('cube14'),gx=gal14?1400:950,gy=gal14?1400:1100,s=gal14?.239:.248,v=gal14?130:40;
 let picks=[],drag=null,af=0;
 const draw=()=>{
 af=0;if(!cv.isConnected)return;
 let A=cos(angle14),B=sin(angle14),C=cos(tilt14),D=sin(tilt14);
 function p(x,y,z){return [450+x*A-y*B,410-(y*A+x*B)*C-z*D,(y*A+x*B)*D-z*C]}
 function grid(x,y,z,u,w,h,c){let t=p(x,y,z),l=p(u,w,h);line(t[0],t[1],l[0],l[1],c,1.5)}
 g.fillStyle='#050b18';g.fillRect(0,0,900,815);glow13(g,450,410,375,'#132a4a');
 for(let i=-300;i<=300;i+=100){grid(i,-300,0,i,300,0,'#294560');grid(-300,i,0,300,i,0,'#294560')}
 let ax=p(-278,0,202);grid(-278,0,-194,-278,0,194,'#93b8d5');say('+'+v+' km/s',clamp(ax[0]-32,15,710),ax[1]-12,'#ffbd91',22);
 let t=rows.map(r=>{let h=r.HA6562_VEL/v;return [...p((r.x-gx)*s,(r.y-gy)*s,clamp(h,-1,1)*194),r,clamp(h,-1,1)]}).sort((a,b)=>b[2]-a[2]);
 picks=[];let chosen;
 for(let [x,y,z,r,h] of t){
 let color=h<0?'rgb('+Math.round(221+144*h)+','+Math.round(239+63*h)+',255)':'rgb(255,'+Math.round(239-134*h)+','+Math.round(223-142*h)+')';
 g.globalAlpha=clamp(.78-z/900,.34,.96);dot(x,y,color,clamp(2.7+(r.logL-36)*.8,2,6));picks.push([x,y,r.REGION_ID]);if(r===a)chosen=[x,y]
 }
 g.globalAlpha=1;let [x,y]=chosen,b=p((a.x-gx)*s,(a.y-gy)*s,0);line(x,y,b[0],b[1],'#81ffe2',3);crosshair13(g,x,y,15,'#81ffe2');
 say('#'+id14+'   '+fmt(a.HA6562_VEL,1)+' km/s',26,46,'#83f1db',26);say('−'+v+' km/s',25,777,'#85bbff',23);say('+'+v+' km/s',745,777,'#ffb087',23);
 };
 cv.style.touchAction='none';cv.style.cursor='grab';
 cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,angle14,tilt14];cv.setPointerCapture(e.pointerId)};
 cv.onpointermove=e=>{if(!drag)return;angle14=drag[2]+(e.clientX-drag[0])*.008;tilt14=clamp(drag[3]+(e.clientY-drag[1])*.008,-1.56,1.56);if(!af)af=requestAnimationFrame(draw)};
 cv.onpointerup=e=>{if(drag&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])<5){
 let b=cv.getBoundingClientRect(),x=(e.clientX-b.left)*900/b.width,y=(e.clientY-b.top)*815/b.height,k=25,id;
 for(let [u,v,j] of picks){let d=Math.hypot(x-u,y-v);if(d<k){id=j;k=d}}
 if(id!=null){id14=id;nebula14()}
 }drag=null};cv.onpointercancel=()=>drag=null;draw()
}
let spec14=0;
function foreground14(){
 let db=load('line14'),f=db.plots[spec14],a=rowObjects(db.fits).filter(r=>r.file===f.file),q=rowObjects(db.data).filter(r=>r.file===f.file),hb=spec14===2;
 let moving=data14().gal[1].find(o=>o.REGION_ID===462);
 tab(nav13()+`<div class=ey>NGC 1433 · Region 462 · VLT MUSE</div><h2>Two velocities in one direction</h2>
 <p>The catalog puts hydrogen 404 km/s away from nitrogen. The original exposures let us isolate a bright point and sample the gas around it.</p>
 <div class=row>${['Nov 21 · Hα','Nov 22 · Hα','Nov 21 · Hβ'].map((s,i)=>button14(s,'spec14='+i+';foreground14()',i===spec14)).join('')}</div>
 ${scopeCanvas('spectrum14',920,640)}
 <p>Each panel uses a separate scale in 10⁻²⁰ erg/s/cm²/Å per spatial pixel. The solid lines mark fitted centers. ${hb?'The hydrogen absorption also appears in the blue spectrum.':'The dashed line marks the catalog Hα prediction. The two bright peaks below are consistent with hydrogen and nitrogen in the galaxy.'}</p>
 <div class=webb14><img src="${f.white}" alt="Continuum source in MUSE cutout"><div>${f.date.slice(0,10)} · ${f.date.slice(11,16)} UTC<p>Median intensity across this wavelength window. The core radius is 0.6″. The gas sample lies 1.25–2″ from the bright point.</p></div></div>
 <div class=row><button id=testRings15 onclick="openField(56)">Test five rings ↗</button><button onclick="gal14=1;id14=462;vel14=true;openField(47)">3D velocities ↗</button><button onclick="gal14=1;id14=462;vel14=false;zoom14=3;layer14='HA6562_VEL';openField(47)">Webb position ↗</button></div>`,
 `<div class=ey>Quality check · potential star overlap</div><h2>Which light belongs to the galaxy?</h2>`+
 stat('RA / Dec','55.531962° / −47.207581°')+stat('Catalog Hα',fmt(moving.HA6562_VEL,1)+' km/s')+stat('Catalog [N II]',fmt(moving.NII6583_VEL,1)+' km/s')+stat('Median of 12 neighbors',fmt(moving.local_v,1)+' km/s')+
 `<h3>Measured in this exposure</h3>`+
 stat('Core absorption',fmt(a[0].optical_kms,1)+' km/s')+
 (hb?'':stat('Ring Hα',fmt(a[1].optical_kms,1)+' km/s')+stat('Ring [N II]',fmt(a[2].optical_kms,1)+' km/s')+stat('Ring Hα relative to host',fmt(a[1].rel_kms,1)+' km/s'))+
 `<p>Catalog values are relative to the galaxy. Exposure velocities use the optical convention in the Solar System barycentric frame. Subtract 1,057 km/s for an approximate host comparison.</p>
 <h3>Gaia DR3 · 4833448928110433792</h3>`+stat('Separation from catalog center','0.166″')+stat('Proper motion','7.52 mas/yr')+stat('Parallax','0.296 ± 0.092 mas')+
 `<p>A moving foreground star can distort a gas measurement. Two nights give a similar separation between absorption and emission. Different apertures and continuum fitting prevent us from assigning the full discrepancy to the star.</p><p>Treat the extreme Hα value as suspect. The spectra give no compelling evidence here for a 400 km/s outflow.</p><a href="https://www.eso.org/qi/catalog/show/436">ESO catalog ↗</a> · <a href="https://gea.esac.esa.int/archive/">Gaia ↗</a>`);
 let {g,line,say}=tenPlot('spectrum14'),low=hb?4840:6545,high=hb?4900:6620,X=w=>82+(w-low)*790/(high-low),v=q.filter(o=>o.wave>=low&&o.wave<=high);
 for(let [i,k,title,c] of [[0,'core','Bright point · absorption','#78e5d6'],[1,'ring','Surrounding ring','#ffbe82']]){
 let vals=v.map(r=>r[k]),lo=Math.min(...vals),hi=Math.max(...vals),Y=x=>264+i*270-(x-lo)*181/(hi-lo);
 say(title,80,45+i*270,c,27);
 for(let h of [lo,(hi+lo)/2,hi]){line(80,Y(h),880,Y(h),'#2c4057');say(fmt(h,0),9,Y(h)+6,'#a4bdd8',20)}
 if(!hb){let x=X(6562.79*(1+(1057+moving.HA6562_VEL)/299792.458));g.setLineDash([5,6]);line(x,72+i*270,x,268+i*270,'#b6a5ce',2);g.setLineDash([])}
 for(let r of a.filter(o=>o.aperture===k)){let x=X(r.center_A);line(x,76+270*i,x,268+270*i,'#d6e6f7aa',2);say(r.line==='NII'?'[N II]':hb?'Hβ':'Hα',x-16,66+i*270,'#fff',22)}
 for(let j=1;j<v.length;j++)line(X(v[j-1].wave),Y(vals[j-1]),X(v[j].wave),Y(vals[j]),c,3)
 }
 for(let w=low;w<=high;w+=15)say(w, X(w)-24,574,'#a9c6df',22);
 say('Air wavelength · Å',350,621,'#c2d5ea',25)
}
