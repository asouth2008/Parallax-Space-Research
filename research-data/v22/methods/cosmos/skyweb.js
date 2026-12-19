let skyData=null,skySection=0,skyKey='',skyCache={},starCache=null,lineCache=null;
function rowObjects(t){return t.data.map(r=>Object.fromEntries(t.columns.map((k,i)=>[k,r[i]])))}
function skyRows(k){skyData??=load('bridges');return skyCache[k]??=rowObjects(skyData[k])}
function goSky(i,k=''){skySection=i;skyKey=k;openField(28)}
function skyDetection(id,a,d){go(2);focus=[a,d];$('region').value=obs[id].field;bands();$('band').value=obs[id].band;exposures();$('exposure').value=id;readCat()}
function skyLink(id,a,d,t){return '<button class=skyVisit onclick="skyDetection('+[id,a,d]+')">'+t+' ↗</button>'}
function gaiaPanel(r){
 return '<h3>Gaia DR3 · '+r.source_id+'</h3>'+stat('Catalog gap',fmt(r.sep,3)+'″')+stat('East / north · mas per year',fmt(r.pmra,3)+' / '+fmt(r.pmdec,3))+stat('Parallax · mas',fmt(r.parallax,3)+' ± '+fmt(r.parallax_error,3))+(r.pc?stat('Inverse parallax',fmt(r.pc,1)+' pc')+stat('Transverse speed',fmt(r.vsky,2)+' km/s'):'<p class=warn>Distance withheld. We require parallax S/N ≥ 10 and RUWE below 1.4.</p>')
}
function planetFlux(k){
 starCache??=new Map(rowObjects(load('planetLight')).map(q=>[q.pl_name,q]));let a=starCache.get(k);if(!a||!a.light_min_a)return '';
 return '<h3>From the star to this orbit</h3>'+stat('Light time at a',fmt(a.light_min_a,4)+' min')+(a.a_star_ms2?stat('Pull of star at a',a.a_star_ms2.toExponential(3)+' m/s²'):'')+(a.flux_a?stat('Flux at a · Earth = 1',fmt(a.flux_a,5))+stat('Ideal blackbody at a',fmt(a.blackbody_a_K,1)+' K'):'')+(a.flux_apo?stat('Apoapsis → periapsis',fmt(a.flux_apo,4)+' → '+fmt(a.flux_peri,4)):'')+'<p class=warn>At one semimajor axis. Zero reflectivity, uniform heat redistribution. A reported circular orbit can be an assumption. Surface conditions remain unknown.</p><button onclick="level(0,&quot;Earth&quot;)">Earth system ↗</button>'
}
function rarPanel(r,v,v2){
 let g=v2*1e6/(r*3.08567758e19),a=v*v*1e6/(r*3.08567758e19),pred=g/(-Math.expm1(-Math.sqrt(g/1.2e-10)));
 return '<details><summary>Gravity at this radius · '+fmt(r,2)+' kpc</summary>'+stat('Observed · v²/r',a.toExponential(2)+' m/s²')+(g>0?stat('Baryonic model',g.toExponential(2)+' m/s²')+stat('Empirical prediction',pred.toExponential(2)+' m/s²'):'')+(v>0?stat('Circular period',fmt(6143.65*r/v,1)+' Myr'):'')+'<p class=warn>McGaugh et al. (2016) fit the relation to SPARC. This is a consistency check. It cannot identify a dark matter particle.</p></details>'
}
function nebulaPanel(k){
 lineCache??=new Map(rowObjects(load('nebulae')).map(x=>[x.Unique_ID,x]));let r=lineCache.get(k);if(!r)return '';
 let s=stat('Proper scale',fmt(r.kpc_arcsec,3)+' kpc/″');
 for(let [c,t] of [['balmer','Hα / Hβ'],['oxygen','[O III] / Hβ'],['sulfur','[S II] 6718 / 6732'],['nitrogen','[N II] / Hα'],['log_Lha','log₁₀ L Hα · erg/s']])if(r[c+3]!=null||r[c+5]!=null)s+=stat(t,fmt(r[c+3],3)+' · '+fmt(r[c+5],3))
 return '<h3>Webb · 3 and 5 pixel extractions</h3>'+s+'<p class=warn>Both lines must reach 5σ within an extraction. The two apertures share light. Luminosity uses the measured flux without dust or lensing corrections.</p>'
}
function connectedSky(){
 let i=skySection,[k,ra,dec,span,ratio,photo]=[['Carina',159.213,-58.624,430,874/1720,'plateCarina'],['Orion',83.81342,-5.37308,272,1,'plateOrion'],['COSMOS',150.09344,2.20572,273,1,'plateCosmos']][i];
 let base=skyRows(k),rows=i===1?base.concat(skyRows('flow')):base,pos=Math.max(0,rows.findIndex(r=>r.name===skyKey||i===0&&'cliff'+r.seq===skyKey||i===1&&r.id==='1'&&r.tracer==='H2')),z=1,dx=0,dy=0,show=true,mid=false,down=null,drag=false;
 const title=r=>i===0?'NIRCam row '+r.seq:i===1?r.tracer?r.tracer+' · '+r.id:'WFI '+r.label:r.name;
 let modes=['Carina','Orion','COSMOS'].map((v,j)=>'<button id=sector'+j+' class="'+(i===j?'on':'')+'" onclick="goSky('+j+')">'+v+'</button>').join('');
 tab('<div class=ey>Connected sky &nbsp; / &nbsp; 0'+(i+1)+'</div><div class=row>'+modes+'<button onclick="openField(30)">Star tracks</button><button onclick="openField(31)">Four filters</button><button onclick="openField(32)">Jet directions</button><button class=on onclick="study(29)">Distance effects →</button></div><h2>'+['The Cosmic Cliffs','The Orion fingers','A pencil beam through time'][i]+'</h2><div class=row>'+(i===0?'<button id=midIR>Show Webb MIRI</button>':'')+'<button id=skyDots>Hide marks</button><button id=magIn>＋</button><button id=magOut>−</button><button id=reAim>Fit</button></div><canvas id=skyLens aria-label="Sky image. Select a source or drag to pan." width=1360 height='+Math.round(1360*ratio)+' style="width:100%;display:block;touch-action:none;cursor:crosshair;background:#030811;margin:12px 0;border-radius:12px"></canvas><div class=ey id=skyBand></div><p id=skyRead></p><div class=row><select aria-label="Sky object" style="max-width:100%" id=skySelect>'+rows.map((r,j)=>opt(j,title(r)+(r.z?' · z '+fmt(r.z,4):''))).join('')+'</select><button id=showOne>Center</button><button id=skyNext>Next →</button></div><div id=moreSky></div>','');
 let el=$('skyLens'),ctx=el.getContext('2d'),W=el.width,H=el.height,im=new Image(),sc=W/span;
 function place(r){return [W/2+dx-(r.ra-ra)*cos(dec*rad)*3600*z*sc,H/2+dy-(r.dec-dec)*3600*z*sc]}
 function draw(){
  ctx.fillStyle='#030812';ctx.fillRect(0,0,W,H);
  if(im.naturalWidth&&im.complete)ctx.drawImage(im,W/2+dx-z*W/2,H/2+dy-z*H/2,z*W,z*H)
  function ring(x,y,c,r){ctx.strokeStyle=c;ctx.beginPath();ctx.arc(x,y,r,0,2*pi);ctx.stroke()}
  ctx.lineWidth=2;
  if(show){
   for(let r of rows){
    let [x,y]=place(r);if(x<0||y<0||x>W||y>H)continue;
    let col=i===0?r.w_label?'#81fff2db':'#ffcc85be':i===2?r.time>10?'#ffc170ec':'#8af7ffc2':r.tracer?'#ffbf66':r.pc?'#7ffff2':'#bca7ff';
    ring(x,y,col,r.tracer?7:5)
    if(r.pa_deg!=null){let t=r.pa_deg*rad,l=14+r.tangential_kms/8;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-l*sin(t),y-l*cos(t));ctx.stroke()}
   }
   if(!i)for(let r of skyRows('jets')){let [x,y]=place(r);ctx.strokeStyle='#ff8ec3';ctx.strokeRect(x-8,y-8,16,16)}
  }
  let [x,y]=place(rows[pos]);ctx.lineWidth=5;ring(x,y,'#101823',18);ctx.lineWidth=3;ring(x,y,'white',18)
  let arc=z<2?30:z<5?10:z<12?5:2;
  ctx.fillStyle='#041020c9';ctx.fillRect(14,H-82,Math.max(236,arc*sc*z+70),70)
  ctx.fillStyle='#e4ffff';ctx.font='bold 23px system-ui';ctx.fillText('N ↑   E ←    '+arc+'″',32,H-48);ctx.fillRect(32,H-31,arc*sc*z,3);
 }
 function loadPhoto(){im.onload=draw;im.src=load(mid?'plateDust':photo);
 txt('skyBand',mid?'Webb · 7.7 / 11.3 / 12.8 / 18 μm · 11 Jun 2022':['Roman · F062 + F213 · 23 Oct 2026','Roman · F213 · 8 Oct 2026','Roman · F158 · 7 Dec 2026'][i]);
 txt('skyRead',mid?'Only the central strip has MIRI coverage. Black marks missing coverage. The 11.3 μm layer uses the independently calibrated MAST mosaic.':['385 young-star candidates. Teal circles have Roman matches, amber circles lack a clean match. Pink squares mark published molecular outflows.','92 Gaia links. Teal marks the 36 passing the distance screen. Amber marks published H₂ and iron features. Tails show travel direction at exaggerated scale. Masked pixels appear black.','470 catalog associations. Amber marks lookback times over 10 billion years. Select a ring to follow its light to the 3D map.'][i])}
 function detail(){
  let r=rows[pos];$('skySelect').value=pos;
  let s='<div class=ey>'+['Crompvoets et al. · 2024','Orion · '+(r.tracer?'Bally et al.':'Gaia DR3'),'COSMOS · DR1.1'][i]+'</div><h2>'+title(r)+'</h2>'+stat('RA · Dec',fmt(r.ra,6)+'° / '+fmt(r.dec,6)+'°');
  if(!i){
   s+=stat('PRF score · candidate',fmt(r.prob))+stat('NIRCam F200W',fmt(r.f200)+' mag')+stat('Nearest MHO '+r.mho,fmt(r.jet_arcsec,2)+'″')+stat('If both are at 2.389 kpc',fmt(r.jet_arcsec*2389/206265,3)+' pc projected');
   if(r.w_label)s+=stat('Roman gap',fmt(r.w_sep,3)+'″')+skyLink(r.w_obs,r.w_ra,r.w_dec,'WFI '+r.w_label);
   if(r.source_id)s+=stat('Gaia DR3',r.source_id);
   s+='<h3>Local MIRI sky · MJy/sr</h3>'+stat('7.7 / 11.3 μm',fmt(r.f770w,1)+' / '+fmt(r.f1130w,1))+stat('12.8 / 18 μm',fmt(r.f1280w,1)+' / '+fmt(r.f1800w,1))+'<p>Median light 2–4″ from the source. Gas, dust, nearby stars and the telescope response all contribute. A nearby outflow can have a different driver.</p><button onclick="level(2,&quot;NGC 3324&quot;)">Cluster in 3D ↗</button> <button onclick="openField(2)">Outflows ↗</button>'
  }else if(i===1){
   s+=r.tracer?stat('Published shift',r.shift_arcsec+'″')+stat('Sky speed',r.tangential_kms+' km/s')+stat('PA east of north',fmt(r.pa_deg)+'°')+stat('Track misses BN/I origin by',fmt(r.miss_arcsec,2)+'″')+stat('Model years back to closest',fmt(r.back_years,0))+'<p>Constant sky speed at 414 pc. Negative time means closest approach lies ahead. Wake widths have no direction. Coordinates come from Gemini work, with no independent Roman motion assigned.</p>':gaiaPanel(r)+skyLink(r.obs,r.ra,r.dec,'Roman detection');
   s+='<button onclick="openField(4)">Orion images ↗</button>'
  }else{
   s+=stat('COSMOS2025 ID',r.Id_COSMOS25)+stat('WFI → catalog',fmt(r.webb_arcsec,3)+'″')+stat('WFI → spectrum',fmt(r.sep,3)+'″')+stat('Spectroscopic z',r.z)+stat('Survey',r.credit)+stat('Lookback',fmt(r.time,4)+' Gyr')+stat('Comoving distance',fmt(r.d,4)+' Gpc')+stat('Proper scale',fmt(r.kpc_arcsec,2)+' kpc/″')+stat('1.58 μm at emission',fmt(r.emitted_um,4)+' μm')+'<button id=flyDeep class=on>Locate in 3D ↗</button><h3>Roman visits · F158</h3>';
   for(let p of skyRows('epochs').filter(x=>x.name===r.name))s+=skyLink(p.obs,p.ra,p.dec,obs[p.obs].time.slice(5,16).replace('T',' ')+' · '+fmt(p.snr,1)+'σ')+' ';
   s+='<p>UTC · Kron flux S/N. Multiple exposures can share a date. The spectrum supplies the redshift. Its confidence flag does not guarantee the image match.</p>'
  }
  if(i===2)s='<button class=on onclick="beamOpen('+pos+')">Inspect four images ↗</button>'+s;if(i===0)s='<button onclick="seeJet('+(r.mho-1631)+')">Nearest outflow ↗</button>'+s;html('rhs',s);if(i===2)$('flyDeep').onclick=()=>level(5,r.name)
 }
 function aim(){let [x,y]=place(rows[pos]);dx+=W/2-x;dy+=H/2-y;draw()}
 function pick(j,center=false){pos=j;detail();if(center){z=Math.max(z,3);aim()}else draw()}
 function mag(f,x=W/2,y=H/2){let nz=clamp(z*f,1,20);dx=(x-W/2)*(1-nz/z)+dx*nz/z;dy=(y-H/2)*(1-nz/z)+dy*nz/z;z=nz;if(z===1)dx=dy=0;draw()}
 function spot(e){let b=el.getBoundingClientRect();return [(e.clientX-b.left)*W/b.width,(e.clientY-b.top)*H/b.height]}
 el.onpointerdown=e=>{el.setPointerCapture(e.pointerId);down=spot(e);drag=false}
 el.onpointermove=e=>{if(!down)return;let a=spot(e),u=a[0]-down[0],v=a[1]-down[1];if(!drag&&Math.hypot(u,v)<9)return;drag=true;dx+=u;dy+=v;down=a;draw()}
 el.onpointerup=e=>{down=null;if(drag)return;let [u,v]=spot(e),best=42,id=-1;rows.forEach((r,j)=>{let [x,y]=place(r),d=Math.hypot(u-x,v-y);if(d<best){best=d;id=j}});if(id>=0)pick(id)}
 el.onpointercancel=()=>down=null;el.onwheel=e=>{e.preventDefault();mag(Math.exp(-e.deltaY*.001),...spot(e))}
 $('skySelect').onchange=e=>pick(+e.target.value,true);$('skyNext').onclick=()=>pick((pos+1)%rows.length,true);$('showOne').onclick=()=>pick(pos,true);
 $('reAim').onclick=()=>mag(1/z);$('magIn').onclick=()=>mag(1.65);$('magOut').onclick=()=>mag(.6);
 $('skyDots').onclick=()=>{show=!show;txt('skyDots',show?'Hide marks':'Show marks');draw()};
 if(!i)$('midIR').onclick=()=>{mid=!mid;txt('midIR',mid?'Show Roman':'Show Webb MIRI');loadPhoto()};
 html('moreSky','<h3>What the evidence supports</h3><p>'+['167 of 385 candidates link to a Roman centroid. The median 7.7 μm environment is 2.26 times brighter than the field comparison. Matching locally in 30″ cells and one-magnitude bins reduces the median ratio to 0.99 for 107 candidates.','The 23 finger directions differ from radial expansion by a median 4.6°. Three published background features move away from that pattern. A straight path is a diagnostic, and shocks can accelerate or change shape.','416 of these 470 associations have ≥3σ Roman flux on three dates. Across 24 shifted controls, 0–8 matches survived the same selection, averaging 3.7.'][i]+'</p><h3>Explore the rest of the sky</h3><div class=row><button onclick="openField(23)">Sun</button><button onclick="openField(26)">Nearby binaries</button><button onclick="openPlanets(&quot;Proxima Cen&quot;)">Planet heating</button><button onclick="openField(0)">LMC variables</button><button onclick="openField(8)">Galaxy gravity</button><button onclick="openField(6)">Lensing</button><button onclick="openField(17)">Webb spectra</button></div>')
 loadPhoto();pick(pos,!!skyKey);skyKey=''
}
function scaleExperiment(){
 const rows=load('scaleLaws'),sets=[
 ['Io and Jupiter','Orbit size','Keep the measured period fixed. The gravitational parameter GM changes as size cubed. This is a scale test using a simulated change to the JPL arc.','openMoons("Jupiter")'],
 ['61 Cygni','Stellar distance','Hold the angular orbit and period fixed. A 10% distance change becomes a 33.1% mass change. The orbit itself is uncertain.','openBinary(5217)'],
 ['Proxima Centauri b','Distance to host from Earth','Hold the received stellar flux and planet orbit fixed. Inferred luminosity changes as distance squared. Heating follows luminosity and ideal temperature follows its fourth root.','openPlanets("Proxima Cen")'],
 ['Orion · H₂ knot 1','Assumed distance','Hold the observed angles and proper motion fixed. Changing the 414 pc baseline changes speed and physical separation together, leaving the projected flight time unchanged.','goSky(1)'],
 ['NGC 3109','Galaxy distance','Hold the 67.3 km/s rotation speed and angular radius fixed. At 1.33 Mpc the ring spans a 6.45 kpc radius. The spherical estimate includes all gravitating matter.','rotationAt("NGC3109")'],
 ['Webb · GOODS North 33','Luminosity distance','Hold both line fluxes fixed. The inferred emitted power changes while the hydrogen line ratio remains unchanged.','level(5,"goods-n-mediumjwst_33")'],
 ['COSMOS 452485','Angular diameter distance','Hold measured redshift and angle fixed. The inferred transverse size changes. Redshift alone sets the wavelength conversion.','goSky(2)']
 ];
 tab('<div class=ey>Connected sky &nbsp; / &nbsp; Measurement model</div><h2>What changes with distance?</h2><p>Try a revision to one measurement. Each calculation starts from the catalog value. The original observations stay fixed.</p><label id=trialText for=trialD></label><input type=range id=trialD min=80 max=120 value=110 style="width:100%"><div class=row><button id=trialReset>Original</button><button id=trialPlus>+10%</button><button onclick="goSky(0)">Image fields ↗</button></div><div id=trialPlot></div>','');
 function redraw(){
  let f=+$('trialD').value/100;txt('trialText','Test scale · '+fmt(f*100,0)+'% of original');
  html('trialPlot',sets.map(([s,t,desc,action],i)=>'<button class=grow data-trial="'+i+'">'+s+' <small>Inspect ↗</small></button>'+rows.filter(x=>x[0]===i).map(([j,k,l,b,n,u])=>{let v=f**n,pc=100*(v-1);return '<div style="margin:10px 4px">'+stat(l,(pc>0?'+':'')+fmt(pc,1)+'%')+'<div style="background:#1d3149;height:5px;position:relative"><div style="position:absolute;left:'+Math.min(50,50+pc/2)+'%;width:'+Math.abs(pc/2)+'%;height:100%;background:'+(pc>0?'#8ae8d5':'#f7c484')+'"></div><div style="position:absolute;width:2px;height:100%;left:50%;background:white"></div></div></div>'}).join('')).join(''));
  for(let e of $('trialPlot').querySelectorAll('button'))e.onclick=()=>{chosenTrial=+e.dataset.trial;redraw();$('rhs').scrollIntoView({block:'nearest'})};
  let [s,t,desc,action]=sets[chosenTrial];
  html('rhs','<div class=ey>'+t+'</div><h2>'+s+'</h2>'+stat('Scale factor',fmt(f,2)+' ×')+rows.filter(r=>r[0]===chosenTrial).map(([i,k,l,b,n,u])=>'<h3>'+l+'</h3>'+stat('Original',fmt(b,4)+' '+u)+stat('Trial',fmt(b*f**n,4)+' '+u)).join('')+'<p>'+desc+'</p><button class=on onclick=\''+action+'\'>Open evidence ↗</button><p class=warn>Each row is a separate thought experiment. The percentage is shared to show sensitivity. The distances do not share one calibration error.</p>')
 }
 let chosenTrial=1;$('trialD').oninput=redraw;$('trialReset').onclick=()=>{$('trialD').value=100;redraw()};$('trialPlus').onclick=()=>{$('trialD').value=110;redraw()};redraw()
}
