let cal22=2,shift22=.15,probe22=0,date22=345,pass22=0,inspect22=68,frame22=0,band22=444,visit22=1,fit22=true,fr22=true,burst22=40,ps22=0,freq22=400,lag22=30,gw22='GW150914';
const pull22=k=>cache19[k+'22']??=load(k+'22'),add22=()=>rowObjects(pull22('sky')).map(r=>({...r,lp:Math.log10(r.pc),lt:Math.log10(r.seconds)}));
const range22=(a,b,n,t)=>`<input id=slide22 type=range min=${a} max=${b} value=${n} aria-label="${t}" ${css21}>`;
const ships22=i=>'<div class=row>'+pull22('probes').paths.map((p,j)=>button14(p.name,'probe22='+j+';pass22=0;study('+i+')',probe22===j)).join('')+'</div>';
function axes22(id,x0,x1,y0,y1,title,axis,n=1){
 let o=tenPlot(id),{g,say,line,cv}=o,W=cv.width,H=cv.height,X=x=>93+(W-128)*(x-x0)/(x1-x0),Y=y=>H-62-(H-132)*(y-y0)/(y1-y0);
 say(title,24,35,sea20,23);say(axis,W-125,35,amber20,20);
 for(let i=0;i<=4;i++){let y=y0+(y1-y0)*i/4,x=x0+(x1-x0)*i/4;line(93,Y(y),W-35,Y(y));say(fmt(y,n),10,Y(y)+6,'#a1b9d1',19);say(fmt(x,x1<10?2:0),X(x)-20,H-24,'#a1b9d1',19)}
 let curve=(a,c,w=3)=>{g.save();g.beginPath();g.rect(93,70,W-128,H-132);g.clip();g.beginPath();a.forEach(([x,y])=>g.lineTo(X(x),Y(y)));g.strokeStyle=c;g.lineWidth=w;g.stroke();g.restore()};
 return {...o,X,Y,curve}
}
function probeView22(){
 let d=pull22('probes'),p=d.paths[probe22],a=rowObjects(d.days).slice(probe22*730,probe22*730+730),v=a.map(r=>r.down/3600);
 tab(menu16()+`<div class=ey>JPL Horizons · 2026 – 2027</div><h2>How far is a day of light?</h2>${ships22(82)}
 ${scopeCanvas('line22',880,470)}<div id=when22></div>${range22(0,729,date22,'Days since 1 January 2026')}
 <div class=row>${button14('12 Dec 2026','date22=345;study(82)',false)}${go21(83,'Future stellar passes')}</div>
 <p>The curve follows light arriving at Earth. Earth moves around the Sun, so our distance from a departing spacecraft can briefly shrink even as its distance from the Sun grows.</p>`,
 `<div class=ey>Vacuum travel · Earth clock</div><h2>${p.name}</h2><div id=leg22></div><button onclick="jump18('${p.name}')">Locate on 12 Dec ↗</button>
 <h3>Voyager 1 crosses 24 hours</h3>${rowObjects(d.times).reverse().map(r=>stat(r.path,r.utc.slice(5,16).replace('T',' · ')+' UTC')).join('')}
 <p>November 2026. Each row solves a different question. When must we transmit for the flight to last 24 hours? When is the simultaneous separation one light-day? When do we receive light that traveled for a day?</p>
 <p>Model times use interpolated barycentric positions. Relativistic delays, plasma and electronics are omitted. No live signal is implied.</p>`);
 function draw(){
 let r=a[date22],{X,Y,g,curve,line,say}=axes22('line22',0,729,Math.min(...v)-.04,Math.max(...v)+.04,'One-way travel · hours','day',2);
 if(!probe22){line(X(0),Y(24),X(729),Y(24),amber20,2);say('24 h',110,Y(24)-9,amber20)}
 curve(v.map((y,i)=>[i,y]),sea20,4);line(X(date22),70,X(date22),408,'#c4e2fe88',2);beam21(g,X(date22),Y(v[date22]),amber20,7);
 html('when22',stat(new Date(Date.UTC(2026,0,1+date22)).toISOString().slice(0,10)+' · UTC',fmt(v[date22],4)+' h'));
 html('leg22',stat('From Sun',fmt(r.au,3)+' AU')+stat('Sent from Earth',fmt(r.up,1)+' s')+stat('Simultaneous',fmt(r.geo,1)+' s')+stat('Received on Earth',fmt(r.down,1)+' s'))
 }draw();$('slide22').oninput=e=>{date22=+e.target.value;draw()}
}
function passes22(){
 let d=pull22('probes'),p=d.paths[probe22],a=rowObjects(d.near).filter(r=>r.craft===p.name),r=a[pass22],alias=s=>s==='CNS5 2891'?'Gliese 445':s;
 let u=Math.round(r.years),dist=(v,w)=>Math.hypot(...v.map((x,i)=>x-w[i])),star=t=>[r.x,r.y,r.z].map((x,i)=>x+t*1.022712e-6*[r.vx,r.vy,r.vz][i]),craft=t=>{let j=Math.min(199,Math.floor(t/500));return p.p[j].map((x,i)=>x+(p.p[j+1][i]-x)*(t/500-j))};
 let lo=Math.max(0,u-10000),hi=Math.min(100000,u+10000),center=craft(u).map((x,i)=>(x+star(u)[i])/2),scale=268/Math.max(...[lo,hi].flatMap(t=>[dist(star(t),center),dist(craft(t),center)]));
 tab(menu16()+`<div class=ey>3D · Heliocentric equatorial frame</div><h2>Where the paths come closest</h2>${ships22(83)}
 <select id=choose22 aria-label="Nearby star" ${css21}></select>${scopeCanvas('path22',850,659)}<div id=gap22></div>
 ${range22(lo,hi,u,'Years after December 2026')}<button onclick="study(83)">Closest approach</button><p>Drag to rotate around the encounter. The thin line joins the two bodies at the same time. Track samples are spaced 500 years apart.</p>`,
 `<div class=ey>${p.name} · forecast</div><h2>${alias(r.star)}</h2>${stat('Years ahead',fmt(u,0))}${stat('Closest gap',fmt(r.gap,3)+' pc')}
${stat('Light travel',fmt(r.gap*3.26156,2)+' years')}${stat('Vary radial velocity',fmt(r.lo,3)+' – '+fmt(r.hi,3)+' pc')}${stat('Straight flight',fmt(r.line,3)+' pc')}
 <h3>Leaving the Sun</h3>${stat('Speed today',fmt(r.now,2)+' km/s')}${stat('After 100,000 years',fmt(r.end,2)+' km/s')}
 <p>Solar gravity slows each probe. We screened ${d.n} nearby stars with space motions and refined twelve encounters per craft. Stars move at constant velocity. The range varies only the stellar radial speed by one reported standard error.</p><p>Unmeasured stars, Galactic tides and future maneuvers could change the ordering.</p>${go21(82,'Travel times')}
 <h3>Five paths near Gliese 445</h3><p>Follow the same moving star across all five calculations. Each row selects that encounter.</p>
 ${rowObjects(d.near).filter(q=>q.star==='CNS5 2891').sort((a,b)=>a.years-b.years).map(q=>{let j=d.paths.findIndex(v=>v.name===q.craft),i=rowObjects(d.near).filter(v=>v.craft===q.craft).findIndex(v=>v.star===q.star);return '<div style="margin:5px 0">'+button14(q.craft+' · '+fmt(q.years/1000,1)+' kyr · '+fmt(q.gap,3)+' pc','probe22='+j+';pass22='+i+';study(83)',j===probe22&&i===pass22)+'</div>'}).join('')}`);
 select19('choose22',a.map((q,i)=>[i,alias(q.star)+' · '+fmt(q.gap,3)+' pc']),pass22,i=>{pass22=+i;study(83)});
 let paint=orbitDrag16($('path22'),proj=>{
 let {g,say,line}=tenPlot('path22'),xy=v=>{let [x,y]=proj(v.map((b,i)=>b-center[i]));return [425+x*scale,332-y*scale]};
 say(p.name,27,39,sea20,26);say(alias(r.star),455,39,amber20,26);
 line(...xy(star(u)),...xy(craft(u)),'#dbe6ff99',2);
 for(let [f,c] of [[craft,sea20],[star,amber20]]){
 for(let i=0;i<100;i++)line(...xy(f(lo+i*(hi-lo)/100)),...xy(f(lo+(i+1)*(hi-lo)/100)),c+(lo+i*(hi-lo)/100<u?'df':'55'),3);
 beam21(g,...xy(f(u)),c,8)}
 let bar=10**Math.floor(Math.log10(195/scale));line(28,626,28+bar*scale,626,'#c1d5ed',3);say(bar+' pc',35+bar*scale,634);
 html('gap22',stat('+'+fmt(u,0)+' years',fmt(dist(star(u),craft(u)),3)+' pc'))
 });$('slide22').oninput=e=>{u=+e.target.value;paint()}
}
function image22(src,n,draw){
 let cv=$('photo22'),g=cv.getContext('2d'),im=new Image;im.onload=()=>{if(cv!==$('photo22'))return;g.setTransform(cv.width/n,0,0,cv.height/n,0,0);g.drawImage(im,0,0,n,n);draw(g)};im.src=src
}
const deck22=(n,s)=>`<div style="display:grid;grid-template-columns:repeat(${n},minmax(0,1fr));gap:7px;margin:12px 0">${s}</div>`;
const photo22=(src,txt)=>`<div><img src="${src}" alt="${txt}" style="image-rendering:pixelated;width:100%;border-radius:7px"><small>${txt}</small></div>`;
function repeatView22(){
 let id=inspect22,h=menu16()+`<div class=ey>Galactic center · repeat imaging</div><h2>Does the change survive?</h2><div class=row>${[68,24,22,38,452].map(i=>button14(i===452?'Webb B 452':'Brick '+i,'inspect22='+i+';study(84)',i===id)).join('')}</div>`;
 if(id===452){
 let d=pull22('edge'),a=rowObjects(d.rows);
 return tab(h+`<h3>Webb · an overlapping tile</h3>${deck22(2,[212,480].map(b=>['ref',''].map((k,i)=>photo22(d.images['b'+b+k],'F'+b+(b===212?'N':'M')+' · '+(i?'12 Sep 2026 · tile 129':'7 Sep 2024'))).join('')).join(''))}
 <p>Native orientations and independent display stretches. Searching around the source itself recovered a visit missed by a wider field’s center search.</p>`,
 `<div class=ey>Webb NIRCam · tile 129 at 16:01 UTC</div><h2>B 452</h2><p>Relative brightness in the added tile compared with each visit below. Each pair gives results for 0.14″ and 0.19″ apertures.</p>
 ${[212,480].map(b=>'<h3>F'+b+(b===212?'N · 60':'M · 57')+' nearby controls</h3>'+['','a','b'].map((k,i)=>stat(['Sep 2024','Sep 12 · 11:47','Sep 12 · 16:43'][i],a.filter(r=>r.ref==='b'+b+k).map(r=>pos21(r.change)+'%').join(' / '))).join('')).join('')}
 <p>At 4.80 μm the same-day spread exceeds the change from 2024 in this tile. Blending, detector sampling and real short-term variation remain possible. The long-term interpretation is weaker.</p>${go21(77,'Neighbor fit')}`)
 }
 let d=pull22('check'),ks=Object.keys(d.imgs),z=rowObjects(d.coords).find(r=>r.id===id),a=rowObjects(d.tests).filter(r=>r.id===id);
 let findings={68:'Webb resolves a group here. In the same Roman detector the F213 aperture fades by 14–21%. Four fitted peaks put most of the change at the center. One late exposure carries the result.',24:'Only this source fades by over 5% in all 16 aperture tests among '+d.npass+' with complete usable results. The threshold was chosen after inspection. Each filter shares a later image across tests.',22:'Changes vary across detectors and apertures. This color outlier offers little evidence of coherent fading.',38:'The registered field suggested brightening. A steep background near a bright neighbor fails the native quality cut. At 2.13 μm fitting a slope even reverses the sign.'};
 tab(h+`<select id=choose22 ${css21} aria-label="Roman exposure"></select>${scopeCanvas('photo22',723,723)}
 <div class=row>${button14('F184 · early','frame22=1;study(84)',frame22===1)}${button14('F184 · late','frame22=7;study(84)',frame22===7)}${button14('F213 · early','frame22=3;study(84)',frame22===3)}${button14('F213 · late','frame22=6;study(84)',frame22===6)}</div>
 <p>October 2026 · Roman WFI. Purple marks missing samples. The marker follows the same sky position. Registration resamples pixels, so the test uses the original detector grid.</p>
 ${id===38?'':`<h3>Does pixel placement explain it?</h3><p>Each source is left out in turn while field stars calibrate position within a pixel and across the frame. The ranges span six methods and two early detectors. Only Brick 68 and Brick 24 stayed negative in every corrected estimate among ${d.nphase} complete cases.</p>
 ${[184,213].map(b=>{let w=rowObjects(d.phase).filter(r=>r.id===id&&r.band===b&&r.late).map(q=>q.corrected);return stat('F'+b+' · corrected',pos21(Math.min(...w))+' to '+pos21(Math.max(...w))+'%')}).join('')}
 <p>Checks share pixels. Their spread measures model sensitivity. The range is not a confidence interval.</p>
 <h3>Move the four peaks together</h3><p>Shift the Webb pattern in each Roman image independently. How often does the central peak still fade? These are trial positions, with no probability weights.</p>
 <div class=row>${[.15,.3].map(v=>button14('±'+v+' pixel per axis','shift22='+v+';study(84)',shift22===v)).join('')}</div>
 ${rowObjects(d.shifts).filter(q=>q.id===id&&q.extent===shift22).map(q=>`${stat('F'+q.band+' · fainter',q.negative+' / '+q.pairs)}
 <div style="border-radius:5px;background:#213149;height:6px"><div style="background:#6ceadd;border-radius:5px;width:${100*q.negative/q.pairs}%;height:100%"></div></div>
 ${stat('Range',pos21(q.low)+' to '+pos21(q.high)+'%')}`).join('')}
 <p>Same detector, sloping background, fixed field calibration. The wide grid deliberately tests large registration errors.</p>`}`,
 `<div class=ey>${id===38?'Rejected':[24,68].includes(id)?'Follow-up candidate':'Comparison source'} · Roman</div><h2>Brick ${id}</h2><p>${findings[id]}</p>
 ${[184,213].map(b=>'<h3>F'+b+' · early pair → later visit</h3>'+deck22(3,ks.filter(k=>k.startsWith('F'+b)).map(k=>photo22(d.stamps[id+k],k.slice(7).replace('WFI','D'))).join(''))+a.filter(r=>r.band===b).map(r=>{let x=[r.small,r.large,r.tilt,r.wide];return stat('D'+r.chip+' → D11',pos21(Math.min(...x))+' to '+pos21(Math.max(...x))+'%')}).join('')).join('')}
 <p>Each range spans two radii and two sky fits. Stamps have independent contrast and detector orientation.</p>
 ${id===38?'':`<h3>Fit four Webb peaks</h3>
 ${deck22(3,[182,212,410].map(k=>photo22((id===68?d.fine:take21('brick').details)[id+'_'+k],'Webb F'+k+(k===212?'N':'M'))).join(''))}
 <p>Central peak on detector 11. Compare three fits that vary the background and centering.</p>
 <div class=row>${['Original','Ramp check','Ramp + survey'].map((k,i)=>button14(k,'cal22='+i+';study(84)',cal22===i)).join('')}</div>
 <p>${['Four peaks from our Webb cutouts and standard Roman pixels.','The same Webb positions with the alternative Roman ramp reduction.','Alternative Roman pixels with up to four positions from the public Webb survey.'][cal22]}</p>
 ${[184,213].map(b=>{let w=rowObjects(d.ramp).filter(r=>r.id===id&&r.band===b&&['flat','shift','slope'].includes(r.model)).map(q=>q[['change','change_alt','survey_alt'][cal22]]);return stat('F'+b+' · D11',pos21(Math.min(...w))+' to '+pos21(Math.max(...w))+'%')}).join('')}`}
 ${id===38?'':`<h3>Webb survey cross-check</h3>
 ${rowObjects(d.survey).filter(q=>q.id===id&&q.band===212).map(q=>stat('Survey RA',fmt(q.ra,6)+'°')+stat('Dec',fmt(q.dec,6)+'°')+stat('F212N row · zero-based',q.row0)+stat('Sky clean flag',q.clean?'Yes':'No')).join('')}
 ${rowObjects(d.neighbors).filter(q=>q.id===id&&q.band===212&&q.gap>0).map(q=>stat('Neighbor · '+fmt(q.gap,3)+'″',fmt(q.ratio*100,1)+'% of core')).join('')}
 <p>The JWST Galactic Center survey independently processed the same 2022 exposures. Relative fluxes above use F212N. The ramp check adds the Roman DUMO array to test whether jump flagging changed the result. Both tests reuse the same observing dates.</p>`}
 ${id===68?'<p>In the original F213 fits, the next two peaks changed by about +2 to +5% and −2 to 0%. The faintest component is unstable. Nearby peaks can trade light in a fit. Both detector sampling and changes since the 2022 Webb positions could bias the result.</p>':''}
 ${id===24?'<h3>A detector check</h3><p>Fits to stellar profiles also favor fading. Yet the early F184 pair, only 101 seconds apart, differs by about 6–11%. A separate visit is needed. The Webb dip at 4.66 μm alone cannot identify an ice species.</p>':''}
 ${id===38?'':button14('Examine Webb colors ↗','target21='+id+';study(78)',false)}`);
 select19('choose22',ks.map((k,i)=>[i,k]),frame22,i=>{frame22=+i;study(84)});
 image22(d.imgs[ks[frame22]],241,g=>halo19(g,z.x+.5,z.y+.5,7,amber20,.83))
}
function ringView22(){
 let d=pull22('ring'),f=band22,a=rowObjects(d.fit).filter(r=>+r.band===f&&r.blur===.55),r=a[visit22],t=rowObjects(d.test).find(r=>+r.band===f&&r.blur===.55&&r.quantity==='wide'),u=rowObjects(d.scale).filter(r=>+r.band===f&&r.aperture==='large'),v=u[1],src=i=>d.pix[''+f+i];
 tab(menu16()+`<div class=ey>Large Magellanic Cloud · JWST NIRCam</div><h2>The changing ring of SN 1987A</h2><div class=row>${[150,200,356,444].map(b=>button14('F'+b+'W','band22='+b+';study(85)',f===b)).join('')}${button14('Trace ridge','fit22=!fit22;study(85)',fit22)}</div>
 ${deck22(3,a.map((q,i)=>`<button onclick="visit22=${i};study(85)" class="${i===visit22?'on':''}"><img src="${src(i)}" style="width:100%" alt="Visit ${i+1}">${q.date.slice(0,10)}</button>`).join(''))}
 ${scopeCanvas('photo22',663,663)}<p>Choose an epoch above. North is up, east is left. Contrast is shared within a filter. The trace fits the light ridge, which can shift as individual knots fade.</p>`,
 `<div class=ey>Webb · programs 1726 & 7575</div><h2>F${f}W</h2>${stat('2022 → Oct 2, 2025',pos21(t.change,2)+'%')}${stat('Oct 2 → Oct 8',pos21(t.repeat,2)+'%')}
 <h3>${r.date.slice(0,10)}</h3>${stat('Ring aperture',fmt(r.wide,4)+' mJy')}${stat('Semimajor axis',fmt(r.major,3)+'″')}${stat('Semiminor axis',fmt(r.minor,3)+'″')}
 <h3>Check against field stars</h3><p>For the first two dates, hold the aperture fixed, match image sharpness and divide by the median change of three field stars.</p>
 ${stat('Adjusted change',pos21((v.adjusted-1)*100)+'%')}${[v.s1,v.s2,v.s3].map((x,i)=>stat('Star '+(i+1),pos21((x-1)*100)+'%')).join('')}
 <p>${f>=356?'The longer-wavelength decline survives this test.':'The reference stars disagree. Treat this band cautiously.'} Different exposure setups limit precision. These sums cannot establish a shock velocity or dust mass.</p>
 <div class=row><button onclick="jump18('SN 1987A · ring')">Find in 3D ↗</button>${go21(19,labs[19])}</div>`);
 image22(src(visit22),221,g=>{if(fit22){g.beginPath();g.ellipse(r.x+.5,r.y+.5,r.a,r.b,r.pa,0,2*pi);g.lineWidth=.62;g.strokeStyle=amber20;g.stroke()}g.fillStyle=sea20;g.fillRect(13,205,1/.026,1);g.font='8px system-ui';g.fillText('1″',13,201)})
}
function radio22(){
 let d=pull22('radio'),f=fr22,a=rowObjects(f?d.fr:d.ps),r=a[f?burst22:ps22],name=q=>f?q.Name:q.name,x=q=>f?q.z:q.pc/1000,delay=w=>4.148808*r.DM*((1000/w)**2-1.5625)/1000;
 tab(menu16()+`<div class=ey>Radio astronomy · dispersive plasma</div><h2>One pulse, many arrival times</h2>
 <div class=row>${button14('101 fast radio bursts','fr22=true;study(86)',f)}${button14('155 pulsars','fr22=false;study(86)',!f)}</div>
 <select id=choose22 ${css21} aria-label="Radio source"></select>
 ${scopeCanvas('delay22',850,405)}<div id=dt22></div>${range22(400,800,freq22,'Frequency in MHz')}
 <p>Move the frequency slider. Free electrons delay lower frequencies more. The calculated curve assumes simultaneous emission across 400–800 MHz, even when observations used another band.</p>
 ${scopeCanvas('dm22',850,400)}<p>Select a point to trace another sightline. DM measures the column of free electrons in pc cm⁻³.</p>`,
 `<div class=ey>${f?'Extragalactic burst':'Milky Way pulsar'}</div><h2 style="overflow-wrap:anywhere">${name(r)}</h2>
 ${stat('DM',fmt(r.DM,3)+' pc cm⁻³')}${stat('400 vs 800 MHz',fmt(r.sweep_ms/1000,3)+' s')}
 ${stat('Galactic longitude',fmt(r.l,2)+'°')}${stat('Latitude',fmt(r.b,2)+'°')}
 ${f?stat('Redshift',fmt(r.z,5))+(r.z>=.02?stat('Lookback',fmt(r.gyr,3)+' Gyr')+stat('Comoving',fmt(r.mpc,1)+' Mpc')+`<button onclick="jump18('${r.Name}')">Find in 3D ↗</button>`:'<p>Local velocities can dominate this low redshift. Distance withheld.</p>')+
 `<h3>How much plasma lies between us?</h3><p>In ${d.n} bursts at z ≥ 0.02, the rank correlation between DM and redshift is ${fmt(d.rho,3)}. Our Galaxy, intervening gas, the host and the immediate source environment all contribute. A single delay cannot locate the gas.</p><p>FRB collaboration · Planck18 distances</p>`:
 stat('Parallax distance',fmt(r.pc,1)+' pc')+stat('Mean electron density',fmt(r.ne,4)+' cm⁻³')+`<p>Dividing the ATNF electron column by this pulsar’s distance estimates the average free-electron density along the path. Gas clumps can dominate the average.</p><button onclick="pulse21=${r.idx};study(79)">Pulsar clocks ↗</button>`}
 <div class=row>${go21(81,'Cosmic ruler')}${go21(87,'Gravity waves')}</div>`);
 let choose=i=>{if(f)burst22=+i;else ps22=+i;study(86)};
 select19('choose22',a.map((q,i)=>[i,name(q)]),f?burst22:ps22,choose);
 function draw(){
 let {X,Y,curve,g,line}=axes22('delay22',400,800,0,delay(400)*1.08,'Delay relative to 800 MHz · seconds','MHz',delay(400)<1?3:2);
 curve(Array.from({length:201},(_,i)=>[400+2*i,delay(400+2*i)]),sea20,4);
 line(X(freq22),70,X(freq22),343,'#c5dafa73');beam21(g,X(freq22),Y(delay(freq22)),amber20,7);
 html('dt22',stat(freq22+' MHz',fmt(delay(freq22),4)+' s behind 800 MHz'))
 }draw();$('slide22').oninput=e=>{freq22=+e.target.value;draw()};
 let {X,Y,g,dot,cv}=axes22('dm22',0,f?1.1:16,0,f?1600:260,'Dispersion measure',f?'redshift':'kpc',0),pts=a.map(q=>[X(x(q)),Y(q.DM)]);
 pts.forEach(v=>dot(...v,sea20+'af',5));beam21(g,X(x(r)),Y(r.DM),amber20,8);cv.style.cursor='pointer';cv.onclick=e=>{let i=pick21(pts,e.offsetX*cv.width/cv.clientWidth,e.offsetY*cv.height/cv.clientHeight);if(i>=0)choose(i)}
}
function waveView22(){
 let d=pull22('wave'),a=rowObjects(d.a),v=rowObjects(d.strain),r=a.find(q=>q.commonName===gw22);
 tab(menu16()+`<div class=ey>GW150914 · LIGO strain at 4,096 Hz</div><h2>Two detectors, one merger</h2>
 <div class=row><span style="color:${sea20}">● Hanford</span> <span style="color:${amber20}">● Livingston · sign reversed</span></div>
 ${scopeCanvas('strain22',900,491)}<div id=lagval22></div>${range22(-41,41,lag22,'Livingston shift in samples')}
 <div class=row>${button14('Zero shift','lag22=0;study(87)',false)}${button14('Align signals','lag22=30;study(87)',false)}${go21(86,'Radio propagation')}</div>
 <p>Slide Livingston forward to line up the final oscillations. Across four filter bands and three time windows the best match puts Livingston first by 30–31 samples, or 7.32–7.57 ms. The plot uses 35–350 Hz. Each trace is whitened and scaled by its own noise.</p>
 <p>This simple alignment illustrates the published event. The formal estimate of about 6.9 ms uses a more complete analysis. A delay alone allows many sky directions.</p>`,
 `<div class=ey>GWOSC · binary catalog</div><h2>Mass and time</h2>
 <select id=choose22 ${css21} aria-label="Binary merger"></select>
 <div class=row>${['GW150914','GW170817'].map(n=>button14(n,"gw22='"+n+"';study(87)",gw22===n)).join('')}</div>
 <p>${r.epoch.slice(0,10)} · ${r.catalog}</p>
 ${stat('Source masses',fmt(r.m1,2)+' + '+fmt(r.m2,2)+' M☉')}${stat('Luminosity distance',fmt(r.mpc,0)+' Mpc')}${stat('Inferred redshift',fmt(r.redshift,3))}
 <h3>How long does the chirp last?</h3>${stat('Source chirp mass',fmt(r.chirp,2)+' M☉')}${stat('Detector frame',fmt(r.detector,2)+' M☉')}${stat('Approx. orbit limit',fmt(r.isco,1)+' Hz')}
 ${r.isco>30?stat('From 30 Hz · idealized',fmt(r.t30,3)+' s'):'<p>The approximate end frequency falls below 30 Hz. Timing estimate withheld.</p>'}
 <p>Redshift stretches the observed signal. Timing assumes a leading-order circular inspiral. The frequency guide assumes zero spin. Both become less accurate near merger.</p>
 <p>${a.length} of 391 records have the selected physical parameters. This selector changes the catalog calculations. The detector traces always show GW150914.</p>`);
 select19('choose22',a.map(q=>[q.commonName,q.commonName]),gw22,n=>{gw22=n;study(87)});
 function draw(){
 let {curve}=axes22('strain22',-180,60,-10,10,'Strain · noise units','ms',0),dt=lag22*1000/4096;
 curve(v.map(q=>[q.ms,q.H]),sea20,2.9);curve(v.map(q=>[q.ms+dt,-q.L]),amber20+'de',2.7);
 let xy=0,xx=0,yy=0;v.forEach((q,i)=>{if(q.ms< -120||q.ms>40)return;let x=q.H,y=-v[i-lag22].L;xy+=x*y;xx+=x*x;yy+=y*y});
 html('lagval22',stat('Livingston shift',pos21(dt,3)+' ms')+stat('Similarity · −120 to +40 ms',fmt(xy/Math.sqrt(xx*yy),3)))
 }draw();$('slide22').oninput=e=>{lag22=+e.target.value;draw()}
}
