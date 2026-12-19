// The full measurement record is decoded only on the first new study.
let evidence23, state23={88:[3,1,0],89:[1,2,1],90:[1,3,2],91:[2,0,0],92:[0,0,0],93:[0,0,0]};
const data23=()=>evidence23??=load('evidence23');
function options23(i,col,labels){
 return '<div class=row>'+labels.map((v,j)=>button14(v,'state23['+i+']['+col+']='+j+';study('+i+')',state23[i][col]===j)).join('')+'</div>';
}
function bar23(name,value,max,unit='',digits=2){
 return stat(name,fmt(value,digits)+unit)+'<div style="height:5px;background:#273448;border-radius:6px;margin:0 0 8px"><div style="height:100%;width:'+Math.min(100,100*Math.abs(value)/max)+'%;border-radius:6px;background:'+(value<0?'#ffa686':'#8ee3d3')+'"></div></div>';
}
function map23(im,ap,annulus){
 const {n,levels}=im.map,c=$('image23'),g=c.getContext('2d'),w=c.width;
 const col=[[6,12,26],[21,48,78],[39,102,130],[93,182,175],[246,219,158],[255,248,229]];
 for(let j=0;j<n*n;j++){
  let v=parseInt(levels[j],16)/3,k=Math.min(4,Math.floor(v));
  g.fillStyle=isNaN(v)?'#46415e':'rgb('+col[k].map((x,i)=>Math.round(x+(v-k)*(col[k+1][i]-x))).join(',')+')';
  g.fillRect(j%n*w/n,Math.floor(j/n)*w/n,w/n,w/n);
 }
 const s=w/(n*im.step);
 for(let r of [ap,...annulus]){
  g.strokeStyle=r===ap?'#ffba86':'#e7f6ff';g.lineWidth=2;
  g.setLineDash(r===ap?[]:[6,5]);g.beginPath();g.arc(w/2,w/2,s*r,0,2*Math.PI);g.stroke();
 }
 g.setLineDash([]);g.fillStyle='#fff';g.font='18px system-ui';
 let size=im.step>.1?2:.5;
 g.fillRect(22,w-27,s*size,3);g.fillText(size+'″',22,w-36);
 g.fillText('N ↑   E ←',w-110,30);
}
function source23(d){
 return '<details style="overflow-wrap:anywhere"><summary>Sources and methods ↗</summary><p>Parallax · Aaron South · 19 Dec 2026. Observations from NASA/ESA/CSA Webb and NASA Roman via STScI MAST. Gaia data from ESA and DPAC. External links require a connection.</p>'+d.sources.map(s=>'<p><a target="_blank" rel="noopener" href="'+s.url+'">'+s.name+'</a></p>').join('')+'</details>';
}
function panels23(i){
 const d=data23(),m=d.images,[a,b,c]=state23[i],opt=(n,l)=>options23(i,n,l);
 let left=menu16(),right='',im,ap,ann=[],paint=()=>{};
 if(i===88){
  let bands=['F770W','F1000W','F1130W','F1500W','F2550W'],idx=c*3+b;
  im=m['n'+bands[a]];let r=im.rows[idx];ap=r.radius;ann=[6,10];
  left+='<div class=ey>Small Magellanic Cloud · NGC 602</div><h2>Inside the orange patch</h2>'+opt(0,bands);
  right+='<div class=ey>MZS-1 · candidate protocluster</div><h2>Does the excess survive?</h2><p>Change the radius, then soften the images to the same approximate resolution.</p>'+opt(1,['2″','3″','4″'])+opt(2,['1″ FWHM','1.5″ FWHM'])+
  stat('Center',fmt(r.center,3)+' MJy/sr')+stat('Local background',fmt(r.sky,3))+stat('Cluster center control',fmt(r.cavity,3))+
  stat('Excess by sky sector',fmt(r.low,3)+' to '+fmt(r.high,3))+
  '<h3>Local excess · MJy/sr</h3>'+bands.map(k=>bar23(k,m['n'+k].rows[idx].excess,14,'',3)).join('')+
  '<p>The orange circle samples the published MZS-1 position. The dashed ring supplies eight possible backgrounds. The bars subtract their median. Negative sky values reflect the mosaic zero level. The sector range describes structure, not a confidence interval.</p><p>The long-wave excess persists as the aperture changes. In a 4″ radius at 1.5″ resolution, the 15 and 25.5 µm major axes point 74° and 71° east of north, with axis ratios 1.24 and 1.21. The shape depends on aperture and background. The image alone cannot count embedded stars or locate them in depth. At an assumed 62 kpc, 3″ spans 0.90 pc.</p>'+button14('Locate MZS-1','jump18(\'MZS-1\')');
 }else if(i===89){
  let idx=c*4+b,short=m.qF1280W.rows[idx],long=m.qF1800W.rows[idx],ratio=long.mJy/short.mJy;
  im=a?m.qF1800W:m.qF1280W;ap=short.radius;ann=[4.5,7];
  left+='<div class=ey>Quasar · z = 6.327</div><h2>J0100+2802</h2>'+opt(0,['F1280W','F1800W']);
  right+='<div class=ey>Observed light → rest frame</div><h2>How red is the source?</h2>'+opt(1,['1.2″','1.8″','2.5″','3.5″'])+opt(2,['Native','0.85″','1.1″'])+
  bar23('12.8 µm → 1.75 µm',short.mJy,1.2,' mJy',4)+bar23('18 µm → 2.46 µm',long.mJy,1.2,' mJy',4)+stat('Fν ratio · long / short',fmt(ratio,3))+
  stat('Blank scatter · mJy',fmt(short.scatter,4)+' / '+fmt(long.scatter,4))+
  stat('Projected radius',fmt(ap*d.kpc_arcsec,1)+' kpc')+
  '<p>Compare the same sky aperture in the two mosaics. Twelve offset apertures estimate background scatter. Calibration and differing PSF wings add uncertainty. These are finite-aperture measurements of the combined source, including any host light.</p><p>The observed color survives changes of aperture and Gaussian smoothing. The exposures span 4–18 Dec 2025. They cannot establish a change between years.</p>'+button14('Locate J0100+2802','jump18(\'J0100+2802\')');
 }else if(i===90){
  const band=['F210M','F410M'][a],sizes=['640','320','160'],all=sizes.map(k=>m[band+'sub'+k]);
  im=all[c];ap=im.rows[b].radius;
  left+='<div class=ey>Webb NIRCam · calibration star</div><h2>C26202 near the edge</h2>'+opt(0,['F210M','F410M'])+opt(2,sizes.map(s=>'SUB'+s));
  right+='<div class=ey>Separate exposures · 13–14 Dec 2026</div><h2>What falls outside?</h2>'+opt(1,all[0].rows.map(r=>r.radius+'″'))+
  all.map((v,j)=>bar23('SUB'+sizes[j],v.rows[b].mJy,a?.22:.65,' mJy',4)+stat('Area sampled',fmt(Math.min(100,100*v.rows[b].coverage),2)+'%')).join('')+
  stat('160 vs 640',fmt(100*(all[2].rows[b].mJy/all[0].rows[b].mJy-1),2)+'%')+
  '<p>Increase the radius from 0.28″ to 1″, then switch bands. The F410M aperture loses part of its outer rim in SUB160. F210M stays covered. These sums omit missing area and do not estimate total flux. The smaller window also clips the sky annulus.</p><p>Lavender marks missing samples. The circles use the catalog direction for display. Fluxes use measured centers.</p>';
 }
 if(im){
  left+='<canvas id="image23" width="600" height="600" style="display:block;width:100%;max-width:520px;border-radius:12px;margin:12px auto" aria-label="Binned intensity map and aperture"></canvas><small>Independent contrast · north up · orange aperture. Derived SCI bins. Display stays fixed as analysis settings change. MZS-1 uses 1″ smoothing, the quasar 0.85″, and the star its native resolution.</small>'+
  '<details style="overflow-wrap:anywhere"><summary>Product and timing</summary><p>'+im.id+'</p>'+stat('ICRS °',im.coord.map(v=>fmt(v,6)).join(' / '))+stat('Start UTC',im.start.slice(0,19))+stat('End UTC',im.end.slice(0,19))+stat('Archive release',im.release.slice(0,19))+stat('File created',im.created.slice(0,19))+stat('Pipeline',im.pipeline+' · '+im.crds)+'<a href="'+im.url+'">Calibrated FITS ↗</a></details>';
  paint=()=>map23(im,ap,ann);
 }
 if(i===91){
  const x=d.roman,method=['psf_flux','aper02_flux','aper04_flux'][a],sn=b?100:30;
  const rows=['near','isolated','all'].map(n=>x.rows.find(v=>v.method===method&&v.sn===sn&&v.neighbors===n));
  left+='<div class=ey>Large Magellanic Cloud · Roman WFI01</div><h2>How often does a star seem to fade?</h2><p>Four separate F213 exposures on 24 Oct 2026, processed in December. Compare the last flux with the median of the first three after calibrating each exposure on a separate half of the sample.</p>'+opt(0,['PSF fit','0.2″ radius','0.4″ radius'])+opt(1,['30 ≤ S/N < 100','S/N ≥100'])+opt(2,['≥5% fainter','≥5% brighter','≥14% fainter'])+
  rows.map((r,j)=>{let n=r[['below','above','deep'][c]];return '<h3>'+['Neighbor within 0.65″','Nearest beyond 1.2″','Full brightness bin'][j]+'</h3>'+bar23(n+' of '+r.n,n*100/r.n,20,'%')+stat('Robust scatter',fmt(r.mad)+'%')}).join('')+
  '<p>Bars span 0–20%. The closer group includes any neighbor below the cutoff in any visit. Sparse bright groups are less precise.</p>';
  right+='<div class=ey>Control · program 1008</div><h2>Would the Brick pass?</h2>'+stat('Mutual matches in all four',fmt(x.matched))+stat('After flags and signal cuts',fmt(x.clean))+stat('95th percentile offset',fmt(x.offset95,3)+'″')+
  '<p>After matching the 30–100 signal-to-noise distributions in bins of five, the unscaled 0.4″ fade rates are 12.38% versus 6.96%. PSF fits give 3.75% versus 3.91%. The field, cadence and selection differ from the Brick. These rates cannot assign a probability to Brick 68 or 24.</p><h3>Repeat coverage</h3><p>MAST returned 30 detector records across both fields, all from 7–20 October. The September F213 skycell contains the Brick on paper but neither detector reaches the positions. No later detector epoch was verified for either Brick source or B 452. The catalog measurements here are a separate LMC control.</p>'+
  button14('Brick 68','inspect22=68;study(84)')+button14('Brick 24','inspect22=24;study(84)')+button14('B 452','inspect22=452;study(84)')+
  '<details><summary>Four acquisitions · UTC</summary>'+x.catalogs.map(v=>stat(v['exposure.start_time'],fmt(v.n)+' rows')).join('')+'</details>';
 }
 if(i===92||i===93){
  const star=i===92,r=d.stellar.rows[a],o=d.orbit,body=o[a?'3':'399'];
  left+=star?'<div class=ey>Gaia DR3 · predicted geometry</div><h2>Barnard’s star on the sky</h2>'+opt(0,d.stellar.rows.map((v,j)=>'#'+(j+1)+' · '+v.date.slice(0,4))):
  '<div class=ey>Solar System · geometric range</div><h2>When are we closest to the Sun?</h2>'+opt(0,['Earth center','Earth–Moon barycenter']);
  left+='<canvas id="curve23" width="760" height="394" style="display:block;width:100%" aria-label="Model comparison"></canvas><input id="time23" style="width:100%" type="range" min=0 max='+(star?140:168)+' value='+(star?70:Math.round(body.days*24))+' aria-label="Sample time"><div id="read23"></div>';
  const series=star?[r.observed,r.bary].map(path=>path.map(p=>Math.hypot(...p))):[body.track],max=Math.max(...series.flat())*1.05;
  left+=star?'<p>Teal includes Earth’s orbit. Gold shows the same two lines of sight at the Solar System barycenter. Slide through 70 days on either side of the predicted minimum.</p>':'<p>Hourly geometric distance above the selected minimum, 1–8 Jan 2027 TDB. The Moon moves Earth around their shared center and shifts the date of perihelion.</p>';
  right+=star?'<div class=ey>Projected encounter · TT</div><h2>'+r.date.slice(0,10)+'</h2><p>Gaia DR3 '+r.id+' · G = '+fmt(r.g,2)+'</p>'+stat('From Earth',fmt(r.mas,1)+' mas')+stat('At barycenter',fmt(r.bary_mas,1)+' mas')+stat('Ignoring radial speeds',fmt(r.noRV_mas,1)+' mas')+stat('Input error scale',fmt(r.pmScale,1)+' mas')+
  '<p>Screened '+d.stellar.count+' sources within 0.070° of the 2016 position. '+d.stellar.missing+' lack proper motion and were held fixed. These are six projected approaches from a limited Gaia sample. The input scale combines marginal motion and parallax errors only. A separate space-motion calculation gives 350.06 mas for pair 1. Varying parallax, motion and radial velocity puts its central 68% between 349.34 and 350.76 mas at the fitted time. Orbital motion, covariance and lensing are omitted. The stars need not be physically close.</p>':
  '<div class=ey>JPL Horizons · DE441</div><h2>'+body.utc.slice(0,10)+'</h2>'+stat('Predicted UTC',body.utc.slice(11,19))+stat('Minimum range',fmt(body.km,0)+' km')+stat('Earth-only ERFA check',fmt(o.erfa.delta_s,2)+' s later')+stat('Change of reference point',fmt((o['3'].days-o['399'].days)*24,3)+' h')+
  '<p>The minimum occurs when relative position and velocity are perpendicular. An independent series calculation checks the Earth-center time. Agreement measures consistency of models, not clock accuracy. The UTC conversion assumes the current leap-second table.</p>'+button14('Voyager light time','study(82)');
  paint=()=>{
   const g=$('curve23').getContext('2d'),n=series[0].length-1,X=k=>96+640*k/n,Y=v=>330-282*v/max;
   function draw(){
    let k=+$('time23').value;g.clearRect(0,0,760,394);g.font='20px system-ui';g.fillStyle='#bed0de';
    for(let j=0;j<=4;j++){let y=Y(j*max/4);g.fillText(fmt(j*max/4,star?2:0),6,y+6);g.fillRect(90,y,650,.6);g.fillText(star?String(35*j-70):fmt(42*j,0),X(n*j/4)-10,362)}
    g.fillText(star?'Separation (arcsec)  /  day from minimum':'Excess range (km)  /  hour after Jan 1',96,29);
    series.forEach((line,j)=>{g.beginPath();line.forEach((v,k)=>g.lineTo(X(k),Y(v)));g.strokeStyle=j?'#f6bf7a':'#76e0cc';g.lineWidth=3;g.stroke()});
    g.fillRect(X(k),40,2,290);
    html('read23',stat(star?'Day '+(k-70):'Hour '+k,series.map(l=>fmt(l[k],3)).join(' / ')+(star?'″':' km')));
   }
   $('time23').oninput=draw;draw()
  };
 }
 tab(left,right+source23(d));paint();
}
