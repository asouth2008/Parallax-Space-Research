let haloKey='ngc6341',haloData12,haloFactor=1,haloSpin=-.68,haloTilt=.53,haloEpoch=0,haloOther=true,haloZoom=1,bandPair=5,pairSize=25,shadeKind='moon',shadeKey='Pandora',align12=0,per12=1,shadeSet,zoomPanel=-1;
function nav12(){return '<div class=row><button onclick="study(39)">Halo orbits</button><button onclick="study(40)">Galaxy colors</button><button onclick="study(41)">Eclipses &amp; transits</button></div>'}
function halo12(){
 if(!haloData12){let a=load('haloIndex');haloData12={items:rowObjects(a.items),runs:rowObjects(a.summaries),cross:rowObjects(a.cross),samples:rowObjects(load('haloTrials'))}}
 return haloData12
}
function haloHome(k){haloKey=k;haloEpoch=0;haloZoom=1;openField(39)}
function haloLab(){
 let d=halo12(),t=d.items,idx=t.findIndex(a=>a.key===haloKey),p=t[idx],j=haloFactor,hs=[.8,1,1.2],runs=d.runs.filter(a=>a.key===p.key),m=runs[j],cross=d.cross.filter(a=>a.key===p.key&&a.halo===hs[j]),mc=d.samples.filter(a=>a.key===p.key&&a.halo===hs[j]),paths=load('haloTracks'+Math.floor(idx/12))[idx%12],sun=load('haloTracks13')[10],base=paths[j],cap=Math.max(11,m.rmax*1.15),ref=t.at(-1),m92=p.key==='ngc6341',pics=m92?load('m92'):[];
 let optK=(k,label)=>'<button onclick="haloHome(&quot;'+k+'&quot;)">'+label+'</button>';
 let when=x=>x==null?'Outside window':fmt(Math.abs(x),2)+' Myr '+(x<0?'ago':'ahead');
 tab(nav12()+`<div class=ey style="margin-top:18px">Milky Way / 166 globular clusters</div><h2>Through the galactic disk</h2><div class=row><select id=haloObj aria-label="Globular cluster">${t.slice(0,-1).map(r=>opt(r.key,r.name)).join('')}</select>${optK('ngc6341','M92')+optK('ngc0104','47 Tuc')+optK('ngc5139','ω Cen')+optK('pal5','Pal 5')}</div>`+scopeCanvas('gc12',1050,750)+
 `<div class=row><button id=run12>Play</button><button id=now12>Now</button><button id=orient12>Edge on</button><button id=top12>Face on</button><button id=others12>${haloOther?'One orbit':'All models'}</button><button id=plus12>+</button><button id=minus12>−</button></div>
 <input id=epoch12 aria-label="Orbit epoch in millions of years" type=range min=-300 max=300 step=2 value="${haloEpoch}" style="width:100%;margin:18px 0 6px"><div style="display:flex;justify-content:space-between"><small>−300 Myr</small><strong id=read12></strong><small>+300 Myr</small></div>
 <p>Drag to rotate. The filled marker follows the selected cluster. Open circles mark plane crossings. Faint points show the other clusters at the catalog epoch. The gold path follows a reference star launched at the Sun’s radius.</p>
 <div class=row><button id=gcMap class=on>Locate in Milky Way ↗</button><button onclick="scaleReturn12(3)">Local Group ↗</button><button onclick="study(34)">Galaxy gravity ↗</button></div>`+
 (m92?`<h3 style="margin-top:20px">Webb’s view of M92</h3><img id=gcPhoto style="width:100%;border-radius:10px" src="${pics[0]}" alt="Two Webb detector fields around M92"><button id=gcDetail>Show detail</button><p>The dark central strip is the detector gap. The dense core was deliberately placed there. Four NIRCam filters reveal stars in the outskirts. <a target=_blank rel=noopener href="https://science.nasa.gov/blogs/webb/2023/02/22/webb-observes-a-globular-cluster-sparkling-with-separate-stars/">NASA, ESA, CSA, A. Pagan (STScI) ↗</a></p>`:''),
 `<div class=ey>Galactocentric orbit / model test</div><h2>${p.name}</h2><div class=row><label>Halo strength <select id=haloAmp>${hs.map((v,i)=>opt(i,(v*100)+'%')).join('')}</select></label></div><div id=instant12></div>`+
 stat('Previous plane crossing',when(m.prev))+stat('Next plane crossing',when(m.next))+stat('Radius range · 600 Myr',fmt(m.rmin,2)+' – '+fmt(m.rmax,2)+' kpc')+
 (p.peri!=null?stat('Published mean apsides',fmt(p.peri,2)+' – '+fmt(p.apo,2)+' kpc'):'')+
 '<h3 style="margin-top:20px">When will it cross again?</h3>'+runs.map((r,i)=>stat([80,100,120][i]+'% halo',when(r.next))).join('')+
 (mc.length?stat('Input trials · middle 68%',fmt(mc[0].next,2)+' – '+fmt(mc[2].next,2)+' Myr')+'<p>256 trials vary distance, radial velocity and correlated proper motions. The range describes measurement sensitivity within the selected model.</p>':'')+
 '<p>Only the halo normalization changes. The disk, bulge and nucleus stay fixed. The published orbits use a different gravity model and averaging interval. The bar, spiral arms and satellites can alter real paths.</p><h3>Catalog epoch</h3>'+
 stat('RA / Dec',fmt(p.ra,4)+'° / '+fmt(p.dec,4)+'°')+stat('Distance from Sun',fmt(p.d,2)+' ± '+fmt(p.d_err,2)+' kpc')+stat('Light travel',fmt(p.light_yr,0)+' years')+stat('Galactic speed',fmt(p.speed,1)+' km/s')+stat('25 yr angular motion',fmt(p.pm_arcsec_25yr,3)+'″')+
 (p.mass_msun?stat('Estimated mass',fmt(p.mass_msun,0)+' M☉')+stat('Half-light radius',fmt(p.half_light_pc,2)+' pc')+stat('Central escape speed',fmt(p.escape_kms,1)+' km/s'):'')+
 '<details><summary>Numerical checks and sources</summary>'+stat('Integration step',fmt(m.dt_myr*1e6,0)+' yr')+stat('Max. step-test offset',fmt(m.step_miss_kpc*1000,4)+' pc')+stat('Relative energy drift',m.drift<1e-7?'&lt; 10⁻⁷':m.drift.toExponential(1))+'<p>The step test compares two integration intervals. Display paths are sampled every 2 Myr. Repeated points do not represent observations at separate epochs.</p><a href="https://people.smp.uq.edu.au/HolgerBaumgardt/globular/orbits.html" target=_blank rel=noopener>Baumgardt et al. ↗</a></details>');
 $('haloObj').value=haloKey;$('haloObj').onchange=e=>haloHome(e.target.value);
 $('haloAmp').value=j;$('haloAmp').onchange=e=>{haloFactor=+e.target.value;haloLab()};
 $('gcMap').onclick=()=>{level(2,p.name);zoom=Math.min(1,14/Math.max(1,p.d));pan=[0,0];queue();if(narrow())$('right').classList.add('open')};
 if(m92){let detail=false;$('gcDetail').onclick=()=>{detail=!detail;$('gcPhoto').src=pics[+detail];txt('gcDetail',detail?'Full field':'Show detail')}}
 let cv=$('gc12'),running=false,last=0,hold;
 function paint(){
 let {g,line,dot,say}=tenPlot('gc12'),u=300*haloZoom/cap,ca=cos(haloSpin),sa=sin(haloSpin),st=sin(haloTilt),ct=cos(haloTilt);
 function proj(x,y,z){return [525+u*(x*ca-y*sa),374-u*((x*sa+y*ca)*st+z*ct)]}
 function pos(v){return proj(v[0]/1000,v[1]/1000,v[2]/1000)}
 let glow=g.createRadialGradient(525,374,0,525,374,330);glow.addColorStop(0,'#1d365d');glow.addColorStop(1,'#050c1b');g.fillStyle=glow;g.fillRect(0,0,1050,750);
 function circle(r,c,w){g.beginPath();for(let k=0;k<=96;k++){let a=k*pi/48;g.lineTo(...proj(r*cos(a),r*sin(a),0))}g.strokeStyle=c;g.lineWidth=w;g.stroke()}
 let gap=cap>55?20:cap>25?10:5;
 for(let r=gap;r<cap*1.6;r+=gap)circle(r,'#40597a88',1.7);
 for(let a=0;a<pi;a+=pi/8)line(...proj(1.5*cap*cos(a),1.5*cap*sin(a),0),...proj(-1.5*cap*cos(a),-1.5*cap*sin(a),0),'#324a6755');
 for(let a of t.slice(0,-1)){let [x,y]=proj(a.X,a.Y,a.Z);dot(x,y,'#a1c4e299',2.7)}
 function trail(P,c,w){g.strokeStyle=c;g.lineWidth=w;g.beginPath();for(let v of P)g.lineTo(...pos(v));g.stroke()}
 let e=150+haloEpoch/2;
 trail(sun[j],'#ffcf8266',2);
 if(haloOther)paths.forEach((P,i)=>{if(i!==j)trail(P,['#98b8fd88','#88d5dc99','#eb98e888'][i],2)});
 trail(base.slice(0,e+1),'#79e1d9',4);g.setLineDash([10,8]);trail(base.slice(e),'#70d1d9ab',3);g.setLineDash([]);
 for(let a of cross){let [x,y]=proj(a.x,a.y,0);g.beginPath();g.arc(x,y,6,0,pi*2);g.strokeStyle='#efb9ff';g.lineWidth=2;g.stroke()}
 let r=base[e],z=pos(r);line(...z,...proj(r[0]/1000,r[1]/1000,0),'#9bd9e779',1.5);
 dot(525,374,'#ffc886',7);dot(...pos(sun[j][e]),'#ffc987',9);dot(...z,'#7cffef',10);markTen(g,...z);
 g.fillStyle='#050d1eee';g.fillRect(0,0,1050,60);g.fillRect(0,692,1050,58);
 say('●  '+p.name,23,39,'#82f5dc',26);say('●  Solar reference',785,39,'#ffcc8f',24);say('Grid   '+gap+' kpc',25,730);say('Solid   past trail     /     Dashed   ahead',535,730);
 txt('read12',haloEpoch===0?'Catalog epoch':(haloEpoch>0?'+':'')+haloEpoch+' Myr');$('epoch12').value=haloEpoch;
 html('instant12',stat('Radius at slider',fmt(Math.hypot(...r)/1000,3)+' kpc')+stat('Height above plane',fmt(r[2]/1000,3)+' kpc'))
 }
 function frame(t){if(!running||!cv.isConnected||page!==1)return;if(t-last>65){last=t;haloEpoch=haloEpoch>=300?-300:haloEpoch+2;paint()}requestAnimationFrame(frame)}
 function pause(){running=false;txt('run12','Play')}
 $('run12').onclick=()=>{if(running)return pause();running=true;txt('run12','Pause');requestAnimationFrame(frame)};
 $('epoch12').oninput=e=>{pause();haloEpoch=+e.target.value;paint()};
 $('now12').onclick=()=>{pause();haloEpoch=0;paint()};
 $('others12').onclick=()=>{haloOther=!haloOther;txt('others12',haloOther?'One orbit':'All models');paint()};
 $('orient12').onclick=()=>{haloTilt=0;paint()};$('top12').onclick=()=>{haloTilt=pi/2;paint()};
 $('plus12').onclick=()=>{haloZoom=Math.min(6,haloZoom*1.35);paint()};$('minus12').onclick=()=>{haloZoom=Math.max(.3,haloZoom/1.35);paint()};
 cv.style.touchAction='none';cv.style.cursor='grab';cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);hold=[e.clientX,e.clientY,haloSpin,haloTilt]};
 cv.onpointermove=e=>{if(hold){haloSpin=hold[2]+.009*(e.clientX-hold[0]);haloTilt=clamp(hold[3]-.01*(e.clientY-hold[1]),-pi/2,pi/2);paint()}};
 cv.onlostpointercapture=()=>hold=null;paint()
}
function scaleReturn12(i){go(0);scale(i)}
function galaxyTest12(n){bandPair=n;openField(40)}
function bandLab(){
 let db=load('pairStack'),a=rowObjects(db.rows).filter(r=>r.pair===bandPair&&r.radius===pairSize/100),pairs=rowObjects(ruler11().pairs).slice(0,10),p=pairs[bandPair],keys=['F115W','F150W','F277W','F444W','R370','R374','R411','R413','R410','R412'],tags=['F115W','F150W','F277W','F444W','158 · Oct','158 · Nov','158 · Dec A','158 · Dec B','106 · Dec A','106 · Dec B'],v=(i,mode='native')=>a.find(r=>r.band===keys[i]&&r.method===mode),good=r=>r&&r.ratio>0&&Math.min(r.front_contrast,r.back_contrast)>=3;
 function row(i){let r=v(i,i<4?'matched':'native');return stat(tags[i],r.ratio>0?fmt(r.ratio,3)+'×'+(good(r)?'':' · weak'):'Insufficient signal')}
 tab(nav12()+`<div class=ey style="margin-top:18px">COSMOS / Webb &amp; Roman</div><h2>Which galaxy is brighter?</h2><div class=row><select id=pairChoice aria-label="Galaxy pair" style="max-width:100%">${pairs.map((o,k)=>opt(k,o.front.slice(7)+' + '+o.back.slice(7)+' · '+fmt(o.angle,3)+'″')).join('')}</select><button id=change12>Radius ${pairSize/100}″</button></div>`+scopeCanvas('images12',980,824)+
 `<div class=row><select id=zoom12 aria-label="Enlarge an exposure"><option value="-1">All images</option>${tags.map((tag,i)=>opt(i,(i>3?'Roman F':'Webb ')+tag)).join('')}</select><button id=advance12>Next image</button></div>`+
 `<p>Tap a panel to enlarge it, then tap again to return. Blue labels mark Webb filters. Gold labels mark Roman visits. All squares span 4.05″. The brightness stretch adjusts in each panel. Gold marks the lower-redshift source. Mint marks the higher-redshift position.</p><div class=row><button id=audit12>Check a Roman brightness change</button><button id=back12>Inspect the pair in depth ↗</button><button id=otherPair12>${bandPair===5?'See the reverse pattern':'Original pair'}</button></div>`+
 scopeCanvas('colorCurve12',960,405)+'<p>Dots show the ratios after matching the image blur across all four bands. Rings use native images. Gold bars show sensitivity to small shifts in aperture position. Above the horizontal line, the higher-redshift source is brighter in that aperture.</p>',
 `<div class=ey>Signal ratio / ${p.back.slice(7)} ÷ ${p.front.slice(7)}</div><h2>${fmt(p.angle,3)}″ apart</h2>`+stat('Lower redshift',p.front+' · '+fmt(p.zl,5))+stat('Higher redshift',p.back+' · '+fmt(p.zs,5))+stat('Lookback difference',p.delta_gyr>.1?fmt(p.delta_gyr,3)+' Gyr':fmt(1000*p.delta_gyr,2)+' Myr')+
 '<h3 style="margin-top:18px">Webb · matched response</h3>'+[0,1,2,3].map(row).join('')+
 (bandPair===5?'<p>The brighter source switches between F150W and F277W at both radii. Four broadband samples bracket the change. They cannot locate its exact wavelength.</p>':bandPair===4?'<p>The order reverses in the opposite direction here. The two apertures disagree on which source is brighter in F150W. The closer entry’s photometric redshift also disagrees with its spectrum. Source blending deserves a check.</p>':'')+
 '<details><summary>Move each center by 0.05″</summary><p>These ranges test 25 combinations of aperture placement. Each center stays fixed or shifts one grid step north, east, south or west. A range spanning 1 allows the ordering to change.</p>'+rowObjects(db.sensitivity).filter(r=>r.pair===bandPair&&r.method==='matched'&&r.radius===pairSize/100).map(r=>stat(r.band,r.independent_min>0?fmt(r.independent_min,3)+' – '+fmt(r.independent_max,3):'Weak signal')).join('')+'</details>'+
 '<h3>Roman · native response</h3>'+[4,5,6,7,8,9].map(row).join('')+
 '<p>October and November 2026 have one F158 visit each. December 7 has two visits per filter. The image resolution differs from Webb. Weak flags mark a local contrast below 3 for either aperture. No variability or physical association is inferred.</p>'+
 '<details open><summary>How the blur is matched</summary><p>We estimated the point response in each Webb band using '+db.stars.join(', ')+' stars respectively, then convolved each image with the other three responses. These are approximate, field-averaged corrections. The original profiles, alternate star splits and both aperture sizes are retained in the research data.</p></details>');
 $('pairChoice').value=bandPair;$('pairChoice').onchange=e=>{bandPair=+e.target.value;bandLab()};$('change12').onclick=()=>{pairSize=pairSize===25?40:25;bandLab()};
 $('audit12').onclick=audit12;$('back12').onclick=()=>{pairPick=bandPair;skyPick=p.j;study(37)};$('otherPair12').onclick=()=>{bandPair=bandPair===5?4:5;bandLab()};
 let im=new Image(),m=tenPlot('images12');
 function redraw12(){
 if(!m.cv.isConnected||!im.naturalWidth)return;
 m.g.fillStyle='#040b18';m.g.fillRect(0,0,980,824);
 if(zoomPanel>=0){
 let k=zoomPanel,F=758,x=490,y=394;
 m.g.drawImage(im,k*81,0,81,81,111,15,F,F);
 m.g.save();m.g.beginPath();m.g.rect(111,15,F,F);m.g.clip();
 for(let [u,w,c] of [[x,y,'#ffc588'],[x-F*p.angle*sin(p.pa*rad)/4.05,y-F*p.angle*cos(p.pa*rad)/4.05,'#83f3db']]){
 m.g.beginPath();m.g.strokeStyle=c;m.g.lineWidth=3;m.g.arc(u,w,pairSize/100*F/4.05,0,2*pi);m.g.stroke()}
 m.g.restore();m.say((k<4?'Webb ':'Roman F')+tags[k],110,810,k<4?'#9ae8fd':'#ffcb8e',32);
 m.line(671,795,671+F/4.05,795,'#f5f8f7',4);m.say('1″',613,805,'#fff',30);return
 }
 for(let k=0;k<10;k++){
 let l=k<9?14+(k%3)*322:14,t=k<9?10+Math.floor(k/3)*203:619,x=l+80,y=t+80;
 m.g.drawImage(im,k*81,0,81,81,l,t,160,160);
 for(let [u,w,c] of [[x,y,'#ffc588'],[x-160*p.angle*sin(p.pa*rad)/4.05,y-160*p.angle*cos(p.pa*rad)/4.05,'#83f3db']]){
 m.g.beginPath();m.g.strokeStyle=c;m.g.lineWidth=2;m.g.arc(u,w,pairSize/100*160/4.05,0,2*pi);m.g.stroke()}
 m.say(tags[k],l+169,t+64,k<4?'#9ae8fd':'#ffcb8e',22);let val=v(k,k<4?'matched':'native');m.say(val.ratio>0?fmt(val.ratio,2)+'×':'—',l+169,t+104,good(val)?'#f0fbff':'#8b9abc',23)
 }
 m.say('●   '+p.front,340,685,'#ffc588',26);m.say('●   '+p.back,340,732,'#83f3db',26)
 }
 function changeView(k){zoomPanel=k;$('zoom12').value=k;redraw12()}
 $('zoom12').value=zoomPanel;$('zoom12').onchange=e=>changeView(+e.target.value);$('advance12').onclick=()=>changeView((zoomPanel+1)%10);
 m.cv.style.cursor='zoom-in';
 m.cv.onclick=e=>{let b=m.cv.getBoundingClientRect(),k=3*Math.floor((e.clientY-b.top)*824/b.height/206)+Math.floor((e.clientX-b.left)*3/b.width);if(zoomPanel>=0)changeView(-1);else if(k>=0&&k<10)changeView(k)};
 im.onload=redraw12;im.src=db.images[bandPair];
 let {g,say,line,dot}=tenPlot('colorCurve12'),XX=i=>[145,340,552,780][i],val=a.filter(o=>o.band.startsWith('F')&&o.ratio>0),M=Math.max(2,...val.map(o=>Math.ceil(Math.abs(Math.log2(o.ratio))))),Y=r=>183-135*Math.log2(r)/M;
 for(let h of [-M,0,M]){line(94,Y(2**h),910,Y(2**h),h?'#344565':'#93aeb9');say(fmt(2**h,3)+'×',6,Y(2**h)+6)}
 let last=null;
 for(let i=0;i<4;i++){let x=XX(i),r=v(i,'matched'),u=v(i);say(tags[i],x-38,373);if(r.ratio>0){let y=Y(r.ratio);let e=rowObjects(db.sensitivity).find(d=>d.pair===bandPair&&d.band===r.band&&d.method==='matched'&&d.radius===pairSize/100);if(e.independent_min>0){let hi=clamp(Y(e.independent_max),37,330),lo=clamp(Y(e.independent_min),37,330);line(x,hi,x,lo,'#ffcf87',3);for(let q of [hi,lo])line(x-9,q,x+9,q,'#ffcf87',2)}if(last)line(...last,x,y,'#60c8c5',3);dot(x,y,good(r)?'#71f4d7':'#73818d',9);last=[x,y]}else last=null;if(u.ratio>0)markTen(g,x,Y(u.ratio))}
}
function shadow12(kind,key){shadeKind=kind;shadeKey=key;align12=0;per12=1;openField(41)}
function overlap12(k,d){
 if(d>=1+k)return 0;if(d<=Math.abs(1-k))return Math.min(1,k*k);
 return (Math.acos(clamp((d*d+1-k*k)/(2*d),-1,1))+k*k*Math.acos(clamp((d*d+k*k-1)/(2*d*k),-1,1))-.5*Math.sqrt(Math.max(0,(-d+1+k)*(d+1-k)*(d-1+k)*(d+1+k))))/pi
}
function shadowLab(){
 let z=load('shadows'),pd=load('pandora'),moon=shadeKind==='moon',sol=shadeKind==='sun',rows=rowObjects(moon?z.moons:sol?z.solar:z.planets),key=moon?'moon':sol?'planet':'pl_name',r=rows.find(a=>a[key]===shadeKey)||rows[0],pan=moon&&r.code===617,star=moon||sol?'Sun':r.hostname;
 let menu=(id,label)=>'<button onclick="shadow12(&quot;'+id.split('|')[0]+'&quot;,&quot;'+id.split('|')[1]+'&quot;)">'+label+'</button>';
 tab(nav12()+`<div class=ey style="margin-top:18px">Orbital geometry / light blocked</div><h2>${r[key]} across ${star}</h2><div class=row>${menu('moon|Pandora','Pandora')+menu('moon|Moon','Earth’s Moon')+menu('sun|Earth','Solar transit')+menu('exo|TRAPPIST-1 e','TRAPPIST-1 e')+menu('exo|WD 1856+534 b','White dwarf')}</div>
 <div class=row style="margin-top:12px"><select id=shadowObj style="max-width:100%" aria-label="Occulting object"></select></div>`+
 scopeCanvas('shadowCanvas',960,580)+`<label>Center offset <input id=offset12 type=range min=0 max=1000 value="${align12}" style="width:58%"> <b id=offsetRead></b></label>`+
 (moon?'<p><label>Size scenario <input id=scenario12 type=range min=0 max=100 value="'+per12*100+'" style="width:55%"></label></p><div class=line><small>Smallest moon / Sun</small><small>Largest moon / Sun</small></div>':'')+
 '<p>Illustrative alignment with a uniform stellar disk. The slider moves the centers from alignment to first contact. The outline marks the stellar limb.</p><button id=source12>View orbital system ↗</button>',
 `<div class=ey>${moon?r.planet+' system':sol?'Solar System from afar':'NASA Exoplanet Archive'}</div><h2 id=fraction12></h2><div id=stats12></div>`+
 (pan?`<h3 style="margin-top:20px">What the sphere misses</h3><p>Pandora’s mean diameter is 81.2 km. Cassini’s mesh spans only ${fmt(pd.width,2)} km along its spin axis. At the most favorable central alignment the Sun still subtends about ${fmt(pd.sun_min,2)} km at the moon.</p>`+stat('Width bound · all tested directions',fmt(pd.limit*100,2)+'%')+stat('With 0.3 km allowance',fmt(pd.pad*100,2)+'%')+
 '<p>Even a favorable observer on Saturn’s reference surface cannot fit the entire solar disk behind this shape under the adopted bounds. The right panel uses the Saturn-facing silhouette and equatorial radius. The left uses mean radii. No event date is predicted.</p><a href="https://sbnarchive.psi.edu/pds4/cassini/saturn_satellite_shape_models_V1_0/document/pandora_document.pdf" target=_blank rel=noopener>Cassini shape model ↗</a>':
 moon?'<p>JPL mean radii and independently varied orbital distances give limiting angular sizes. A real eclipse depends on surface location, orbital tilt, phase and shape. Gas giants use a reference radius.</p>':
 '<p>For an aligned transit the fraction of light lost equals the ratio of disk areas, capped at 100%. Grazing geometry, limb darkening, blended light and differing catalog fits can change the measured depth. Planet radii often come from the same transits.</p>')+
 (moon?'':stat('Systems sampled · planet entries',fmt(z.planets.data.length,0))+'<p>Earth and the other Solar System planets are shown as they would appear crossing the Sun from far away.</p>'));
 let sel=$('shadowObj');sel.replaceChildren(...rows.map((q,i)=>new Option((moon?q.planet+' · ':'')+q[key],i)));sel.value=rows.indexOf(r);
 sel.onchange=e=>shadow12(shadeKind,rows[+e.target.value][key]);$('source12').onclick=()=>{if(moon){moonID=+r.code;study(12)}else if(sol)level(0,r.planet);else openPlanets(r.hostname)};
 function paint(){
 let {g,say}=tenPlot('shadowCanvas'),R=moon?r.planet_radius:0,D=moon?r.a_km*(1+r.ecc*(1-2*per12)):0,L=moon?z.au*(r.near_au*(1-per12)+r.far_au*per12):0;
 let k=moon?r.radius_km*(L-R)/((D-R)*z.sun):sol?r.radius_km/z.sun:r.ratio,d=align12/1000*(1+k),b=overlap12(k,d);
 txt('fraction12',fmt(100*b,5)+'% blocked'+(pan?' · sphere':''));txt('offsetRead',fmt(d,2)+' R★');
 html('stats12',stat('Radius ratio',fmt(k,5))+stat('Central spherical depth',fmt(Math.min(100,100*k*k),5)+'%')+(moon?stat('Diameter ratio range',fmt(r.min_ratio,3)+' – '+fmt(r.max_ratio,3))+stat('Reference radius',fmt(R,0)+' km'):(sol?'':stat('Catalog depth',fmt(r.pl_trandep,5)+'%')+stat('Host radius',fmt(r.st_rad,4)+' R☉')+stat('Planet radius',fmt(r.pl_rade,3)+' R⊕'))));
 function disk(cx,u,shape){
 let y=295,grad=g.createRadialGradient(cx,y,u*.6,cx,y,u*1.43);grad.addColorStop(0,'#ffcf78');grad.addColorStop(1,'#eca05c00');g.fillStyle=grad;g.fillRect(cx-u*1.45,y-u*1.45,u*2.9,u*2.9);
 g.beginPath();g.arc(cx,y,u,0,2*pi);g.fillStyle='#ffcf80';g.fill();
 g.fillStyle='#0b1424';g.strokeStyle='#4e6379';g.lineWidth=2;g.beginPath();
 if(shape){let size=u*(L-pd.eq)/(D-pd.eq)/z.sun;for(let [a,b] of pd.yz)g.lineTo(cx+d*u+a*size,y+b*size);g.closePath()}else g.arc(cx+d*u,y,k*u,0,2*pi);
 g.fill();g.stroke();g.strokeStyle='#fff6caaa';g.setLineDash([6,7]);g.beginPath();g.arc(cx,y,u,0,2*pi);g.stroke();g.setLineDash([])}
 if(pan){say('Mean radii',143,56,'#ffcf81',28);say('Cassini silhouette',588,56,'#7ee2cc',28);for(let [i,c] of [239,719].entries()){g.save();g.beginPath();g.rect(i*480,70,478,460);g.clip();disk(c,166,i);g.restore()}say('Same angular scale   /   Saturn-facing view',194,548)}
 else{let u=211/Math.max(1,k),cx=480-Math.min(200,d*u/2);disk(cx,u,false);say('Uniform disk   /   '+star,24,47,'#ffcf81',25);say(r[key],32,554,'#96edda',26)}
 }
 $('offset12').oninput=e=>{align12=+e.target.value;paint()};if(moon)$('scenario12').oninput=e=>{per12=e.target.value/100;paint()};paint()
}
let growth12=0,pass12='F158';
function audit12(){
 const a=load('pairStack').audit,rows=rowObjects(a.target).filter(d=>d.radius===pairSize/100&&d.band===pass12),k=pass12==='F158'?1:0,r=rows[growth12+1],b=rows[0],c=rowObjects(a.native).find(d=>d.radius===r.radius&&d.band===r.band);
 tab(nav12()+`<div class=ey style="margin-top:18px">Roman WFI / December 7, 2026</div><h2>Did the galaxy brighten?</h2><p>COSMOS 388757 has the largest F158 change in this sample at both aperture sizes. Inspect the dark patch just above and to the right of the center in the first image.</p><div class=row><button id=band12>${pass12} ⇄</button><button id=ap12>Radius ${r.radius}″</button><select id=grow12 aria-label="Pixel mask"><option value="-1">No mask</option><option value="0">Negative pixels</option><option value="1">Expand by 1 pixel</option><option value="2">Expand by 2 pixels</option></select></div>`+scopeCanvas('auditPanel',940,532)+
 `<p>Both images use the same stretch and span 1.25″. The gold circle marks the aperture. Coral marks samples omitted in both images. The mask excludes locations affected by negative values in any of the four coadds. Expanding the mask tests sensitivity to nearby pixels.</p><div class=row><button onclick="openField(44)">Trace to detectors ↗</button><button id=full12>View in Roman + Webb ↗</button><button id=return12>Galaxy pairs</button></div>`+
 `<h3 style="margin-top:26px">Across 16 million sky pixels</h3><p>In the earlier coadds, 1,887 negative pixels coincide across F106 and F158. The later pair shares 1,080. Comparing earlier and later coadds in the same filter gives zero common negative pixels in this region. Shifting the earlier pair by 16, 32 or 64 pixels in either horizontal direction leaves at most three coincidences.</p>`,
 '<div class=ey>Second signal ÷ first signal</div><h2>'+fmt(r.ratio,3)+'×</h2>'+stat('Original ratio',fmt(b.ratio,3)+'×')+stat('Omitted area',fmt(100*r.removed,1)+'%')+stat('Earlier signal',fmt(r.a,4))+stat('Later signal',fmt(r.b,4))+stat('Original rank by change',c.keep?'#'+c.rank_abs+' of '+load('pairStack').counts[pass12+pairSize]:'Below contrast cut')+
 '<p>Signals are aperture means after local background subtraction. A mask changes which part of the galaxy is sampled. The remaining difference has no calibrated significance.</p><h3>Why the signal is suspect</h3><p>Both filters show a negative patch at the same location in the earlier visit. The apparent increase shrinks when those samples are excluded. The two filters can share errors. Flag this position for checks of the individual exposures before testing for variability.</p><a target="_blank" rel="noopener" href="https://roman-docs.stsci.edu/roman-news-hub/known-issues">Roman commissioning limitations ↗</a>');
 $('grow12').value=growth12;$('grow12').onchange=e=>{growth12=+e.target.value;audit12()};
 $('ap12').onclick=()=>{pairSize=pairSize===25?40:25;audit12()};$('band12').onclick=()=>{pass12=k?'F106':'F158';audit12()};
 $('return12').onclick=bandLab;$('full12').onclick=()=>openCos11('COSMOS 388757');
 const {g,say}=tenPlot('auditPanel'),D=17;
 for(let t=0;t<2;t++){
 let x=24+t*467,y=62,z=a.pixels[k+2*t];
 say(t?(k?'16:07 UTC':'15:42 UTC'):(k?'15:28 UTC':'15:03 UTC'),x,40,'#cde8ff',30);
 for(let j=0;j<25;j++)for(let i=0;i<25;i++){
 let h=clamp((z[j][i]-240)/300,0,1);
 g.fillStyle='rgb('+Math.round(230*h)+','+Math.round(246*h)+','+Math.round(25+230*h)+')';
 g.fillRect(x+i*D,y+j*D,D,D);
 if(growth12>=0&&a.cut[growth12][j][i]&&Math.hypot(i-12,j-12)<=r.radius*20){g.fillStyle='#ff745f99';g.fillRect(x+i*D,y+j*D,D,D)}
 }
 g.beginPath();g.arc(x+12.5*D,y+12.5*D,r.radius*20*D,0,2*pi);g.lineWidth=3;g.strokeStyle='#ffce81';g.stroke();
 }
}
