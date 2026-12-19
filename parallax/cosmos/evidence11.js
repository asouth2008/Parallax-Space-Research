let linePick=5,nodPick=3,apPick=5,widthPick=27,cutPick=3,skyPick=10,skyA=25,pairPick=5,angle11=.81,arm11=1.58,showMarks=true,cosCache11,rulerCache11;
function cos11(){return cosCache11??=rowObjects(load('coslink'))}
function ruler11(){return rulerCache11??=load('rulerData')}
function links11(){return '<div class=row><button onclick="study(36)">Webb spectra &amp; images</button><button onclick="study(37)">Roman + Webb</button><button onclick="study(38)">Angular ruler</button></div>'}
function findLine(k){let i=rowObjects(load('lineMode').values).filter(t=>t.pixels===5&&t.nod===3).findIndex(r=>r.Unique_ID===k);if(i>=0)linePick=i;openField(36)}
function lines11(){
 const u=load('lineMode'),all=rowObjects(u.values).filter(o=>o.nod===nodPick&&o.pixels===apPick),v=all[linePick],k=v.Unique_ID,s=rowObjects(u.rows).find(o=>o.Unique_ID===k&&o.nod===nodPick),t=rowObjects(u.trials).filter(o=>o.pixels===apPick&&o.nod===nodPick&&o.halfwidth===widthPick/1000),p=t.find(o=>o.Unique_ID===k),[imgs,slit]=load('slit'+linePick);
 function med(e){let a=t.filter(o=>!!o.edge===e&&o.minsn>0&&o.minsn>=cutPick).map(o=>o.fold).sort((a,b)=>a-b),n=a.length;return n?fmt((a[n>>1]+a[(n-1)>>1])/2,2)+'× · '+n+' targets':'No qualifying targets'}
 let label=(l,id,values,unit='')=>'<label>'+l+' <select id='+id+'>'+values.map(a=>opt(a,a+unit)).join('')+'</select></label> ';
 tab(links11()+`<h2>Where does the hydrogen land?</h2><div class=row><select id=lineObj style="max-width:100%" aria-label="JADES galaxy">${all.map((a,i)=>opt(i,a.Unique_ID+' · z '+fmt(a.z_Spec,3))).join('')}</select></div>
 <img alt="JADES NIRCam cutouts" style="width:100%;margin-top:16px" src="${imgs}"><div style="display:flex;justify-content:space-around;color:#9be6da;font-size:13px"><span>F090W</span><span>F150W</span><span>F277W</span><span>F444W</span></div>
 <p>Same target in four Webb bands. Each image has its own stretch. The spectrum below spreads light from left to right within each panel.</p>
 <div style="display:flex;justify-content:space-around;color:#ffcb95"><b>Hβ</b><b>[O III] 5007</b><b>Hα</b></div><img style="width:100%" src="${slit}" alt="G395M two-dimensional spectra from three and two nod reductions">
 <p>Three nods above and two below. Each strip shows 33 wavelength samples centered on a predicted line. Bright pixels have a larger flux relative to their error. Dark flanking traces can result from background subtraction.</p>
 <div class=row><button id=skyLine>Locate in 3D ↗</button><button id=fullLine>All hydrogen lines ↗</button></div>`,
 `<div class=ey>JADES / 17 extended-range targets</div><h2>Prism or grating?</h2><div class=row>${label('Pixels','ap11',[3,5])}${label('Nods','nod11',[2,3])}${label('Red window ±','wd11',[22,27,30],' nm')}${label('Min. S/N','sn11',[0,3,5])}</div>`+scopeCanvas('fold11',810,445)+
 stat('Grating Hα / Hβ · narrow',fmt(v.grism_ab,3))+stat('Hα to [O III] peak offset',Math.abs(s.ha_row-s.o3_row)+(Math.abs(s.ha_row-s.o3_row)===1?' row':' rows'))+stat('Prism / grating · normalized',p.minsn>0?fmt(p.fold,2)+'×':'Unstable')+stat('Weakest window S/N',fmt(p.minsn,2))+
 '<h3>Median by observed Hα wavelength</h3>'+stat('Over 5.30 µm',med(true))+stat('5.10 to 5.30 µm',med(false))+
 `<p>For each instrument mode we divide the Hα + [N II] window by the [O III] doublet window. A value of 1 means the modes agree. Dim points fall below the selected precision cut. Nonpositive fluxes are omitted.</p><p class=warn>All seven at the red end have low Hα / Hβ in four grating extractions. Weak grating signals can inflate the ratios between modes. Both modes use extended calibration. These shared data cannot establish unusual gas or dust.</p><a href="https://doi.org/10.1093/mnras/stag939" target=_blank rel=noopener>JADES calibration · Appendix A ↗</a>`);
 for(let [id,val,f] of [['lineObj',linePick,i=>linePick=i],['ap11',apPick,i=>apPick=i],['nod11',nodPick,i=>nodPick=i],['wd11',widthPick,i=>widthPick=i],['sn11',cutPick,i=>cutPick=i]]){$(id).value=val;$(id).onchange=e=>{f(+e.target.value);lines11()}}
 $('skyLine').onclick=()=>loc11(k);$('fullLine').onclick=()=>{edgeKey=k;study(35)};
 let {cv,g,line,dot,say}=tenPlot('fold11'),spots=[],X=a=>84+(a-5.1)*1960,Y=f=>360-Math.log2(clamp(f,.25,16)*4)*46;
 for(let a of [.25,.5,1,2,4,8,16]){line(82,Y(a),767,Y(a),a===1?'#9ccbd3':'#23354b');say(a+'×',9,Y(a)+7)}
 for(let a of [5.1,5.2,5.3,5.4])say(fmt(a,1),X(a)-16,399);
 line(X(5.3),65,X(5.3),360,'#ecb477');say('Mode ratio    /    Hα wavelength in µm',70,37);
 all.forEach((o,i)=>{let r=t.find(q=>q.Unique_ID===o.Unique_ID),x=X(o.ha_um),y=Y(r.fold);if(!(r.minsn>0))return;dot(x,y,r.minsn<cutPick?'#677184':o.edge?'#ffbd7a':'#77e8d4',8);if(i===linePick)markTen(g,x,y);spots.push([x,y,i])});
 hitPlot(cv,spots,i=>{linePick=i;lines11()})
}
function loc11(k){level(5,k);if(narrow())$('right').classList.add('open')}
function openCos11(k){let i=cos11().findIndex(r=>r.name===k);if(i>=0)skyPick=i;openField(37)}
function cosLab11(){
 let rows=cos11(),v=rows[skyPick],pairs=rowObjects(ruler11().pairs),rel=pairs.filter(r=>r.i===skyPick||r.j===skyPick),p=rel.find(r=>r===pairs[pairPick])||rel[0],j=p&&(p.i===skyPick?p.j:p.i),mate=p&&rows[j],labels=['F062 · Oct','F062 · Nov','F106','F158','F115W','F444W'];
 tab(links11()+`<div class=ey style="margin-top:20px">COSMOS / 470 spectroscopic links</div><h2>One patch of sky, six views</h2><div class=row><select id=cos11 aria-label="COSMOS object">${rows.map((r,i)=>opt(i,r.name+' · z '+fmt(r.z,4))).join('')}</select><button id=marks11>${showMarks?'Hide marks':'Mark positions'}</button><button onclick="skyPick=0;cosLab11()">Highest z</button></div>`+scopeCanvas('mosaic11',936,740)+
 `<p>Roman WFI in the first four panels. Webb NIRCam in the last two. Each square spans 4.05″ with north up and east left. White bars span 1″. Mint marks the target. Gold marks a nearby catalog position if in frame. Each stretch is local. Black margins indicate missing coverage.</p><div class=row><button onclick="loc11(cos11()[skyPick].name)">Locate in 3D ↗</button><button id=other11>Other filters ↗</button><button onclick="study(38)">Measure the field ↗</button></div>
 <h3>Light at different depths</h3>`+scopeCanvas('field3d',900,474)+`<label>Turn from sky to depth <input type=range id=angle11 min=0 max=90 value="${Math.round(angle11/rad)}" style="width:65%"></label><p>Select a dot or turn the field sideways. The width and height show angular offsets. Depth shows comoving distance from 0 to 9 Gpc on a separate scale.</p>`,
 `<div class=ey>${v.name} / spectroscopic z ${fmt(v.z,5)}</div><h2>${fmt(v.time,3)} billion years ago</h2>`+
 stat('WFI position',fmt(v.w_ra,6)+'° / '+fmt(v.w_dec,6)+'°')+stat('1″ at emission',fmt(v.kpc_arcsec,3)+' kpc')+stat('Lyα observed',fmt(v.lya_um,4)+' µm')+
 (v.lya_um>.76?'<p>The full Roman F062 band lies blueward of redshifted Lyα. Intervening hydrogen can strongly suppress its light. A faint image alone cannot determine distance.</p>':'')+
 `<h3>Contrast against nearby sky</h3><div class=row><button id=aperture11>Radius ${skyA/100}″ · change</button></div>`+labels.map((s,i)=>stat(s+' · '+(v['day'+i]||'uncovered'),fmt(v['b'+i+'_'+skyA],2))).join('')+
 `<p>Central aperture minus the median of 16 surrounding apertures, divided by their robust scatter. Neighbors and structured light affect this score. The score is descriptive. A dash indicates insufficient usable pixels or scatter.</p><h3>Close on the sky</h3><div class=row><select aria-label="Pair within six arcseconds" id=pairs11 style="max-width:100%">${!p?opt(-1,'Explore 183 pairs'):''}${pairs.map((r,i)=>opt(i,fmt(r.angle,3)+'″ · '+r.front.slice(7)+' / '+r.back.slice(7))).join('')}</select></div>`+
 (p?stat('Other position',mate.name)+stat('Angular separation',fmt(p.angle,4)+'″')+stat('Light travel difference',fmt(p.delta_gyr,4)+' Gyr')+stat('Radius at foreground',fmt(p.plane_kpc,2)+' kpc')+`<button id=mate11>Center on ${mate.name} →</button>${pairRead11(p)}<h3 style="margin-top:20px">What would a lens require?</h3><p>If the separation were the Einstein radius of a circular lens at z = ${fmt(p.zl,4)}, the mass inside that projected radius would need to be <b>${p.trial_msun.toExponential(2)} solar masses</b>. This is a hypothetical threshold. No ring, lens or mass is inferred here.</p><button onclick="study(6)">Explore modeled lenses ↗</button>`:'<p>No second catalog match within 6″. Choose another pair above.</p>'));
 $('cos11').value=skyPick;$('cos11').onchange=e=>{skyPick=+e.target.value;cosLab11()};
 $('pairs11').value=p?pairs.indexOf(p):-1;$('pairs11').onchange=e=>{let i=+e.target.value;if(i<0)return;pairPick=i;skyPick=pairs[i].j;cosLab11()};
 if(p)$('mate11').onclick=()=>{pairPick=pairs.indexOf(p);skyPick=j;cosLab11()};
 $('aperture11').onclick=()=>{skyA=skyA===25?40:25;cosLab11()};
 $('marks11').onclick=()=>{showMarks=!showMarks;cosLab11()};
 $('other11').onclick=()=>beamOpen(rowObjects(load('beamInfo').items).findIndex(r=>r.name===v.name));
 let im=new Image(),m=tenPlot('mosaic11'),id=skyPick;
 im.onload=()=>{if(!m.cv.isConnected)return;
 for(let k=0;k<6;k++){
 let x=12+(k%3)*309,y=12+Math.floor(k/3)*362;
 m.g.drawImage(im,k*81,id%10*81,81,81,x,y,294,294);m.say((k<4?'WFI   ':'Webb   ')+labels[k],x+5,y+328,k<4?'#ffbe85':'#93ebd9',24);
 if(!v['c'+k]){m.say('No coverage',x+65,y+150);continue}
 m.line(x+16,y+273,x+16+294/4.05,y+273,'#ffffff',4);
 if(showMarks){m.g.lineWidth=2;m.g.strokeStyle='#72f9de';m.g.beginPath();m.g.arc(x+147,y+147,skyA/100*294/4.05,0,2*pi);m.g.stroke();
 if(p){let tx=147-(mate.w_ra-v.w_ra)*cos(v.w_dec*rad)*3600*294/4.05,ty=147-(mate.w_dec-v.w_dec)*3600*294/4.05;if(Math.max(Math.abs(tx-147),Math.abs(ty-147))<134){m.g.strokeStyle='#ffb26a';m.g.beginPath();m.g.arc(x+tx,y+ty,13,0,2*pi);m.g.stroke()}}}
 }};im.src=load('cosview'+Math.floor(id/10));
 function depth(){
 let {cv,g,say,dot,line}=tenPlot('field3d'),spots=[],pos=(x,y,d)=>[450+cos(angle11)*x+sin(angle11)*d,230+y],proj=r=>pos((150.094-r.w_ra)*4080,(2.206-r.w_dec)*4080,(r.d-4.5)*77);
 for(let d of [-346.5,-115.5,115.5,346.5]){let a=pos(-160,-160,d),b=pos(160,-160,d),c=pos(160,160,d),e=pos(-160,160,d);line(...a,...b);line(...b,...c);line(...c,...e);line(...e,...a);if(angle11>.48)say(fmt(d/77+4.5,0)+' Gpc',pos(0,0,d)[0]-28,441)}
 for(let x of [-160,160])for(let y of [-160,160])line(...pos(x,y,-346.5),...pos(x,y,346.5));
 rows.forEach((r,i)=>{let [x,y]=proj(r);dot(x,y,'#83c9ea9e',3.3);spots.push([x,y,i])});
 if(p){line(...proj(v),...proj(mate),'#ffc17d',2);dot(...proj(mate),'#ffc17d',8)}
 dot(...proj(v),'#76ffda',8);markTen(g,...proj(v));say('●   '+v.name,28,37,'#76ffda');if(p)say('●   '+mate.name,620,37,'#ffc17d');
 hitPlot(cv,spots,i=>{skyPick=i;cosLab11()})
 }
 $('angle11').oninput=e=>{angle11=e.target.value*rad;depth()};depth()
}
const auKm11=149597870.7,pcAU11=206264.806247;
function sizeText11(au){return au<.001?fmt(au*auKm11,2)+' km':au<1e4?fmt(au,4)+' AU':au<pcAU11*1000?fmt(au/pcAU11,3)+' pc':fmt(au/pcAU11/1000,4)+' kpc'}
function rulerTarget11(r,i){
 let au=0,desc='Catalog distance',extra='';
 if(active===0){
  if(i===3)return null;
  let d=Math.hypot(...r.p.map((v,j)=>v-points[3].p[j]));au=d/pcAU11;desc='Earth system · '+day;
  if(i>0&&i<=8)extra=stat('Disk diameter',fmt(2*load('phys')[i-1].radius_km/auKm11/au,2)+'″')
 }else if(active===1){au=Math.hypot(...r.p);desc='Space motion model · '+fmt(au,3)+' pc'}
 else if(active===2||active===3)au=r.d*1000;
 else if(active===4){au=r.d*1e6/(diskMode?1:1+r.cz/299792.458);desc=diskMode?'SPARC · local approximation':'2MRS · Hubble flow model'}
 else{au=r.d*1e9/(1+r.z);desc='Planck18 · z = '+fmt(r.z,5)}
 return au>0?{name:r.name,desc,au,extra}:null
}
function rulerPanel11(r,i){
 let a=rulerTarget11(r,i);if(!a)return '';
 return '<h3>Angular ruler</h3>'+stat('Width of 1″',sizeText11(a.au))+a.extra+'<button onclick="openField(38)">Telescope scales ↗</button>'
}
function planetScale11(p){
 if(!(p.sy_dist>0&&p.a>0))return '';
 return '<h3>Seen from Earth</h3>'+stat('Orbital scale · a / distance',fmt(p.a/p.sy_dist*1000,4)+' mas')+stat('One arcsecond',fmt(p.sy_dist,3)+' AU')+'<p>Semimajor axis expressed as an angle. Phase, tilt and glare affect apparent separation and visibility.</p><button id=hostRuler11>Compare telescope scales ↗</button>'
}
let hostRuler11=null;
function rulerLab11(){
 let data=ruler11(),q=cos11()[skyPick],curve=rowObjects(data.chart),current=hostRuler11||rulerTarget11(points[chosen],chosen),z=q.z;
 hostRuler11=null;
 let examples=[current,{name:'Proxima Centauri',au:rowObjects(load('near'))[0].d,desc:'Nearby stars'},{name:'Crab Nebula',au:6500/3.26156,desc:'Milky Way · assumed 6,500 ly'},{name:'Andromeda',au:1000*rowObjects(load('group')).find(o=>o.name==='Andromeda').d,desc:'Local Group'},{name:q.name,au:q.kpc_arcsec*1000*pcAU11,desc:'At emission · z '+fmt(q.z,4)}].filter(Boolean);
 tab(links11()+`<h2>How wide is one arcsecond?</h2><p>Move a fixed angle through the atlas. Both telescopes use the same trial wavelength.</p><label>Wavelength <strong id=wave11></strong> <input style="width:58%" type=range id=w11 min=90 max=220 step=1 value="${Math.round(arm11*100)}"></label>`+scopeCanvas('width11',938,564)+'<p>Dots mark the ideal Rayleigh criterion of a circular opening, 1.22 λ/D. The spans use logarithmic spacing. Real images also depend on sampling, sensitivity, glare, lensing and the telescope optics.</p><div class=row><button onclick="go(0)">Return to the map</button><button onclick="openPlanets(&quot;HR 8799&quot;)">HR 8799 planets ↗</button><button onclick="study(10)">Direct imaging ↗</button></div>',
 `<div class=ey>Planck18 / physical length at emission</div><h2>The turn at z ≈ 1.59</h2>`+scopeCanvas('turn11',816,460)+`<label>Redshift <input id=z11 type=range style="width:75%" min=1 max=1600 value="${Math.round(z*100)}"></label><div id=values11></div><p>The same angle spans the greatest physical width near z = 1.59. Beyond that turn, 1″ covers less material at emission even as comoving distance grows. The curve assumes an unlensed view.</p><button id=zLink>Return to ${q.name} ↗</button>`);
 function paint(){
 let {line,dot,say}=tenPlot('width11'),ray=d=>1.22*arm11*1e-6*pcAU11/d,webb=ray(6.5),roman=ray(2.4);
 txt('wave11',fmt(arm11,2)+' µm');say('Webb   '+fmt(webb,3)+'″',24,43,'#76f4d6',25);say('Roman   '+fmt(roman,3)+'″',344,43,'#ffc084',25);say('Reference   1″',685,43,'#d9e6ff',25);
 let lo=Math.min(...examples.map(a=>Math.log10(a.au*webb))),hi=Math.max(...examples.map(a=>Math.log10(a.au))),X=f=>50+840*(Math.log10(f)-lo)/(hi-lo);
 examples.forEach((a,i)=>{let y=136+i*98;say(a.name,24,y-40,'#f1f6fd',23);say(sizeText11(a.au)+'   /   1″',620,y-40,'#d6e6ff',22);
 line(50,y,890,y,'#27334a',2);line(X(a.au*webb),y,X(a.au),y,'#7288a6',3);dot(X(a.au*webb),y,'#76f4d6',8);dot(X(a.au*roman),y,'#ffc084',8);dot(X(a.au),y,'#d9e6ff',7)});
 let p=tenPlot('turn11'),Xz=v=>65+v*44,Y=k=>380-k*36;
 for(let i of [0,2,4,6,8]){p.line(65,Y(i),770,Y(i));p.say(i,22,Y(i)+8)}
 for(let i of [0,4,8,12,16])p.say(i,Xz(i)-9,418);
 for(let i=1;i<curve.length;i++){let a=curve[i-1],b=curve[i];p.line(Xz(a.z),Y(a.kpc_as),Xz(b.z),Y(b.kpc_as),'#70e1cd',3)}
 let j=Math.min(799,Math.floor(z*50)),interp=k=>curve[j][k]+(curve[j+1][k]-curve[j][k])*(z*50-j),d=interp('kpc_as');
 p.say('kpc per arcsecond',28,37);p.say('Redshift',353,451);p.line(Xz(z),Y(d),Xz(z),380,'#ffc081');p.dot(Xz(z),Y(d),'#ffc081',10);
 html('values11',stat('Trial redshift',fmt(z,2))+stat('Cosmic age',fmt(interp('age_gyr'),3)+' Gyr')+stat('1″ at emission',fmt(d,3)+' kpc')+stat('Webb · trial scale',fmt(d*webb*1000,1)+' pc')+stat('Roman · trial scale',fmt(d*roman*1000,1)+' pc')+(current?'<h3>'+current.name+'</h3><p>'+current.desc+'</p>'+stat('Webb · trial scale',sizeText11(current.au*webb))+stat('Roman · trial scale',sizeText11(current.au*roman))+(current.extra||''):''))
 }
 $('zLink').onclick=()=>study(37);$('w11').oninput=e=>{arm11=+e.target.value/100;paint()};$('z11').oninput=e=>{z=+e.target.value/100;paint()};paint()
}
function pairRead11(p){
 if(!p||p.angle>=2)return '';
 let db=ruler11(),match=r=>r.front===p.front&&r.back===p.back,a=rowObjects(db.peaks).filter(r=>match(r)&&r.both_above4),b=rowObjects(db.colors).filter(r=>match(r)&&r.radius===skyA/100),find=k=>b.find(r=>r.band===k);
 let out='<h3 style="margin-top:22px">Which one is brighter?</h3><button class=on onclick="galaxyTest12('+rowObjects(ruler11().pairs).findIndex(match)+')">Test all four Webb bands ↗</button><p>Farther '+p.back.slice(7)+' divided by nearer '+p.front.slice(7)+' in equal apertures. Bars to the right favor the farther object.</p>';
 let ratios=['F115W','F444W'].map(k=>find(k));
 for(let r of ratios){
  if(!r)continue;
  let val=r.ratio,ok=val>0&&r.contrast_fore>=3&&r.contrast_back>=3,f=ok?Math.min(50,15*Math.abs(Math.log2(val))):0;
  out+=stat(r.band,ok?fmt(val,2)+'×':'Weak signal')+`<div style="background:#070e1b;height:10px;position:relative;border-radius:4px"><div style="position:absolute;height:10px;left:${val<1?50-f:50}%;width:${f}%;background:${val<1?'#fbb482':'#7de4d3'}"></div><div style="border-left:1px solid white;height:14px;position:absolute;left:50%;top:-2px"></div></div>`
 }
 if(p.back==='COSMOS 412841')out+='<p>The brighter source switches between the two Webb bands. The reversal survives both aperture sizes and two levels of smoothing. Webb recorded both on the same date.</p>';
 return out+stat('Two peaks above threshold',a.length+' / 6 views')+'<details><summary>Peak separation by image</summary>'+a.map(r=>stat(r.band.replace('_',' · '),fmt(r.peak_as,3)+'″')).join('')+'<p>Search within 0.22″ of each catalog position. Both peaks must exceed four times the local scatter. Sizes and centroids can differ by filter. Neither the blur nor the aperture losses have been matched between telescopes.</p></details>'
}
