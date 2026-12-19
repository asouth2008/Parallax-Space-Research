// Parallax · Aaron South. Numerical evidence and images load separately.
let evidence25,plates25,blink25;
const data25=()=>evidence25??=load('evidence25'),pic25=k=>(plates25??=load('plates25'))[k];
const pick25=[0,0,0,0,0,0],mode25=[0,0,0,0,0,0],view25=[1,2,0,0,0,0];
function stop25(){clearInterval(blink25);blink25=null}
function play25(){
 if(blink25){stop25();$('play25').textContent='Blink epochs';$('top25').style.opacity=$('mix25').value/100;return}
 $('play25').textContent='Pause';
 let toggle=true;
 blink25=setInterval(()=>{if(!$('top25'))return stop25();$('top25').style.opacity=+(toggle=!toggle)},850)
}
function choices25(i,labels,which='pick25'){
 const a=which==='pick25'?pick25:which==='mode25'?mode25:view25;
 return '<div class=row>'+labels.map((s,j)=>button14(s,which+'['+(i-102)+']='+j+';study('+i+')',a[i-102]===j)).join('')+'</div>'
}
function record25(list){
 return '<details class=files24><summary>Evidence · '+list.length+' files</summary><small>UTC · release refers to the archived observation. A file may have been generated later.</small>'+list.map(p=>'<p><a target="_blank" rel="noopener" href="'+p.url+'">'+p.id+'</a><br>'+p.instrument+' · '+p.program+' · '+p.band+'<br>Acquired '+p.start+' to '+p.end+'<br>Created '+p.created+'<br>Public '+(p.release||'timestamp unavailable')+'<br>'+p.context+' · '+p.pipeline+'<br><small>SHA-256 '+(p.startByte?'SCI strip ':'')+p.sha256+'</small></p>').join('')+'</details>'
}
function chart25(values,caption,point=false,guide=null){
 let X=values.map(r=>r[0]),Y=values.map(r=>r[1]),lo=Math.min(...Y),hi=Math.max(...Y),x=t=>60+523*(t-Math.min(...X))/(Math.max(...X)-Math.min(...X)||1),y=v=>203-153*(v-lo)/(hi-lo||1);
 let s='<svg viewBox="0 0 614 250" width="100%" role="img" aria-label="'+caption+'"><rect width="614" height="250" rx="14" fill="#061124"/><g fill="#c8d9f0" font-size="15"><text x="23" y="26">'+caption+'</text>';
 for(let v of [lo,(lo+hi)/2,hi])s+='<path d="M58 '+y(v)+' H588" stroke="#344257"/><text x="53" y="'+(y(v)+5)+'" text-anchor="end">'+v.toPrecision(3)+'</text>';
 if(guide!==null)s+='<path d="M'+x(guide)+' 38 V210" stroke="#ffbd72" stroke-width="2" stroke-dasharray="4 4"/>';
 if(!point)s+='<polyline stroke="#80dbc9" stroke-width="2.4" fill="none" points="'+values.map(([u,v])=>x(u)+','+y(v)).join(' ')+'"/>';
 for(let [u,v] of values)s+='<circle r="'+(point?4:2.6)+'" fill="#9deee2" cx="'+x(u)+'" cy="'+y(v)+'"><title>'+u.toFixed(4)+' · '+v.toPrecision(4)+'</title></circle>';
 return s+'<text x="58" y="234">'+Math.min(...X).toFixed(3)+'</text><text x="586" y="234" text-anchor="end">'+Math.max(...X).toFixed(3)+'</text></g></svg>'
}
function panels25(i){
 stop25();
 const d=data25(),n=i-102,a=pick25[n],b=mode25[n],c=view25[n],rs=d.products;
 const opt=(x,m)=>choices25(i,x,m),tag=(k,v)=>stat(k,v),f=(x,r=2)=>fmt(x,r);
 let L='',R='',files=[],at='',map='';
 if(i<104){
  const isA=i===102,k=(isA?'A':'B')+(isA?['F158','F106','F184'][a]:'F158'),o=d.roman.tests[k],
    dates=isA?['Nov 5',a===1?'Nov 17':'Nov 16','Dec 15']:['Nov 7','Dec 1','Dec 7'],
    v=['early','middle','late','middlediff','latediff'][c],q=o.contrasts,
    pos=isA?'55.566163° · −47.218395°':'264.343789° · +73.128312°',rad=b?.30:.20;
  L='<div class=ey>Roman · '+(isA?'1089 · NGC 1433 field':'1084 · PFAC field')+'</div><h2>AT 2026'+(isA?'anyj':'aobq')+'</h2>'+ (isA?opt(['F158','F106','F184']):'<p>F158 · WFI01 and WFI03</p>')+
   opt([...dates,'Δ middle','Δ late'],'view25')+
   '<div class=plate24><img alt="Reference epoch" src="'+pic25(k+'early')+'"><img id=top25 alt="Selected epoch or difference" src="'+pic25(k+v)+'"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="'+(rad*100/8.91)+'" stroke="#ffe198" stroke-width=".45" fill="none"/><path d="M50 37V44 M50 56V63 M37 50H44 M56 50H63" stroke="#ffe198" stroke-width=".45"/><path d="M5 94h11.22" stroke="white" stroke-width=".6"/><text x="5" y="91" fill="white" font-size="3.8">1″</text></svg></div>'+
   '<div class="row"><button id=play25 onclick="play25()">Blink epochs</button><label>Blend from '+dates[0]+' <input id=mix25 type=range min=0 max=100 value=100 oninput="stop25();$(\'play25\').textContent=\'Blink epochs\';$(\'top25\').style.opacity=this.value/100"></label></div>'+
   '<p>ICRS '+pos+' · north up · east left<br>Difference from the first image shows gains in amber and losses in blue. Dark gaps can be missing data.</p>';
  R='<h3>Flux inside a fixed aperture</h3>'+opt(['0.20″','0.30″'],'mode25')+o.epochs.map((r,j)=>tag(dates[j]+' · '+r.n+' frames',f(b?r.ap30:r.ap20,1)+' nJy')).join('')+
   '<h3>Changes and control scatter</h3>'+q.map((r,j)=>tag(['Middle − early','Late − early','Late − middle'][j],f(r.tests[b].delta,1)+' ± '+f(r.tests[b].noise,1)+' nJy')).join('')+
   '<p>Median stacks on a common sky grid. The ± values measure local offset-aperture scatter. They exclude calibration and aperture correction.</p>'+
   (isA?'<p>The source brightened in November and faded by December 15. The final excess over November 5 depends on the aperture. The nearby supernova SN 2026ahvu lies '+f(d.sep,1)+'″ away.</p>'+button14('Separate the two objects','study(107)'):'<p>The sampled flux rises. A bright star about 5.5″ away changes its diffraction pattern. The last step has '+q[2].tests[b].rank+' of '+q[2].tests[b].n+' field offsets at least as extreme. Treat the trend as provisional.</p>')+
   '<p>Originally reported by P. M. Cao, Anna Cao and Alex Cao. <a target="_blank" rel="noopener" href="https://www.wis-tns.org/object/2026'+(isA?'anyj':'aobq')+'">TNS record ↗</a></p>';
  files=rs.filter(r=>r.field===k[0]&&r.band===k.slice(1))
 }else if(i===104){
  const p=d.pulse,keys=['wfi01_f129','wfi05_f158','wfi05_f184','wfi08_f184'],t=keys[a],g=p.groups.find(r=>r.tag===t),v=p.curves.filter(r=>r.obs.endsWith(t)),m=p.window[b],u=100;
  L='<div class=ey>Roman · 1097 and 1098 · December</div><h2>Does the dip travel with the star?</h2>'+opt(['01 · F129','05 · F158','05 · F184','08 · F184'])+chart25(v.map(r=>[r.t,u*(r.rel-1)]),'Relative flux (%) · elapsed minutes',true)+
    '<p>ICRS 136.353804° · −70.065093°<br>'+v[0].start.slice(0,19)+' UTC · '+v.length+' exposures. Each panel has its own median. Empty intervals lack samples.</p>';
  if(!a){
    L+='<label>Scan six-exposure windows <input id=scan25 type=range min=0 max=24 value="'+b+'" oninput="windowRead25(+this.value)"></label><div id=reading25></div>';
    R='<h3>After allowing the window to move</h3>'+tag('Largest dip','2.08%')+tag('Windows tested','25')+tag('Deeper comparison stars','0 / 627')+'<p>Each control also gets its deepest window. One rank among 628 is the finest empirical comparison. The star was selected from the same data, so this cannot establish discovery significance.</p>'+button14('See the original window','study(97)')
  }else{
    R='<h3>Earlier observations</h3>'+tag('Maximum six-point contrast',f(u*g.deepest)+'%')+tag('Controls at least as deep',g.trialAbove+' / '+g.trialN)+tag('Control 95th percentile',f(g.trial95*u)+'%')+tag('Zero image flags',g.strict+' / '+g.n);
    if(a>1)R+='<h3>Four selected detector images</h3>'+p.pairs[a-2].tests.map(t=>tag(t.method.replace('native','Radius 0.').replace('clean','DQ zero · 0.')+'″',f(t.change*100)+'%')).join('')+'<p>Two bright points compared with two fainter ones, chosen after inspecting the curve.</p>'
  }
  R+='<p>Changes on other detectors weaken a single warm-pixel explanation. No independent F129 repeat, period or eclipse is established. Blending and time-dependent detector response remain possible.</p>';
  files=rs.filter(r=>r.field==='P'&&r.obs.endsWith(t))
 }else if(i===105){
  const p=d.peg,r=b?20:30,cut=['all','blue','red','bright'][c],row=p.rows.find(x=>x.r===r&&x.limit===.09&&x.cut===cut),key=['color','f115w','f277w'][a],
   sel=p.pairs.filter(t=>[true,t.color<0,t.color>=0,t.m115<23.5][c]&&Math.hypot(t.x,t.y)<2*r);
  L='<div class=ey>Webb · NIRCam · Local Group</div><h2>Pegasus W</h2>'+opt(['Color','F115W','F277W'])+'<div class=plate24><img alt="Pegasus W registered NIRCam images" src="'+pic25('peg'+key)+'"><svg viewBox="0 0 120 120"><g fill="none" stroke-width=".28"><circle cx="60" cy="60" r="'+r+'" stroke="#ffcd80"/><circle cx="60" cy="60" r="'+2*r+'" stroke="#99badf" stroke-dasharray="2 2"/><path d="M58 60h4M60 58v4" stroke="white"/>'+sel.map(v=>'<circle cx="'+(60-v.x)+'" cy="'+(60-v.y)+'" r=".76" stroke="'+(Math.hypot(v.x,v.y)<r?'#ffcd80':'#90c3ff')+'"/>').join('')+'</g></svg></div><p>ICRS 358.312428° · +22.102411° · north up, east left. The circles mark matched detections. Blue is F115W, orange is F277W. Rows are leveled for display.</p>';
  R='<h3>Compare the center with its surroundings</h3>'+opt(['30″','20″'],'mode25')+opt(['All','Color < 0','Color ≥ 0','F115W < 23.5'],'view25')+tag('Inside '+r+'″',row.inner)+tag('Outside · 3× area',row.outer)+tag('Area-adjusted excess',f(row.excess,1)+' ± '+f(row.sigma,1))+tag('Radius at 915 kpc',f(915000*r/206265,1)+' pc')+'<p>Color is F115W minus F277W in AB magnitudes. Reciprocal matches within 0.09″. Uncertainty assumes independent Poisson counts. Foreground sources and uneven completeness limit a membership claim.</p>';
  at='Pegasus W';files=rs.filter(r=>r.field==='Pegasus')
 }else if(i===106){
  const g=d.lines[a],names=['O3','Oweak','Hb','Ha'],k=names[b],line=g.lines[k];
  L='<div class=ey>Webb · NIRSpec · Skyfire</div><h2>Predict a second line</h2>'+opt(d.lines.map(t=>String(t.key)))+opt(['[O III] 5008','[O III] 4960','Hβ','Hα'],'mode25');
  if(line)L+=chart25(line.samples.map(v=>v.slice(0,2)),'Flux density (µJy) · wavelength (µm)',false,line.pred)+tag('Predicted',f(line.pred,5)+' µm')+tag('Centroid',f(line.center,5)+' µm')+tag('Difference',f(line.dv,1)+' km/s');
  else L+='<p>Hα would be at '+f(d.rest.Ha*(1+g.z),3)+' µm, outside the usable spectrum.</p>';
  L+='<p>ICRS '+f(g.ra,6)+'° · '+f(g.dec,6)+'°<br>Use the stronger oxygen line to predict the other wavelengths. The gold dash marks the prediction. The anchor line itself is a self-check.</p>';
  R='<h3>From spectrum to distance</h3>'+tag('Oxygen redshift',f(g.z,5)+' ± '+f(g.zErr,5))+tag('Cosmic age',f(g.age,3)+' Gyr')+tag('Lookback',f(g.lookback,3)+' Gyr')+tag('Projected scale',f(g.scale,2)+' kpc / ″')+tag('Alternative model age',f(g.ageAlt,3)+' Gyr')+'<p>Planck18 provides the map distance. The alternative is a flat model with H₀ = 70 and Ωₘ = 0.30. The redshift error covers sampled noise only. Wavelength calibration and centroid choice add uncertainty.</p>';
  if(line)R+=tag('Integrated line flux',f(line.flux*1e18,2)+' × 10⁻¹⁸ erg/s/cm²')+tag('Formal signal / noise',f(line.sn,1))+'<p>These are selected line systems. Narrow windows may lose broad wings. Source classification needs more than a wavelength match.</p>';
  at='Skyfire '+g.key;files=rs.filter(r=>r.id===g.id)
 }else{
  const S=d.other.filter(q=>q.id.startsWith('jw16613')),v=S[a],r=rs.find(t=>t.id===v.id);
  L='<div class=ey>Webb · SN 2026ahvu · December 8</div><h2>Two objects in one galaxy field</h2>'+opt(['G140M','G235M','G395M'])+chart25(v.bins.map(j=>[(j.lo+j.hi)/2,j.med/1000]),'Median flux density (mJy) · wavelength (µm)')+'<p>ICRS '+f(r.ra,6)+'° · '+f(r.dec,6)+'°<br>Spectra of the named supernova. No spectral classification is transferred to AT 2026anyj.</p>'+button14('Return to AT 2026anyj','study(102)');
  R='<h3>Cross-check the grating overlaps</h3>'+tag('Angular separation',f(d.sep,2)+'″')+d.joins.map(v=>tag(f(v.lo,3)+'–'+f(v.hi,3)+' µm',f(v.ratio,3)+' ± '+f(v.scatter,3))).join('')+'<p>Compare shorter-range to longer-range flux density over the shared wavelengths. Scatter is robust point-to-point dispersion. Differences in slit losses, wavelength sampling and weak flux can affect the ratio.</p><p>The spectra were acquired and released on December 8. Roman measured the other position on December 15. Proximity on the sky alone does not establish the distance of the transient.</p>';
  files=rs.filter(r=>r.field==='SN')
 }
 if(at)map=button14('Locate '+at,"jump18('"+at+"')",true);
 tab(L,R+'<div class=row>'+map+'</div>'+record25(files)+'<div class=line></div><div class=row>'+labs.slice(102,108).map((v,j)=>button14(v,'study('+(102+j)+')',j===n)).join('')+'</div><p>Parallax · Aaron South · v25<br>Roman WFI and Webb via MAST · NASA / STScI / Caltech-IPAC · ESA / CSA</p>');
 if(i===104&&!a)windowRead25(b)
}
function windowRead25(j){
 mode25[2]=j;const m=data25().pulse.window[j];
 html('reading25',stat('Start UTC',m.start.slice(11,19))+stat('F129 depth',fmt(m.depth*100,3)+'%')+stat('Local control scatter',fmt(m.controlMAD*100,3)+'%'))
}
