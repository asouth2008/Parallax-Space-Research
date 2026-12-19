let disks,evData,aud,discKey='NGC3198',diskMode=false,flash=null;
function rotationAt(n){discKey=n;openField(8)}
function galaxyMap(n){go(0);scale(4,true);let j=points.findIndex(r=>r.name===n);choose(j<0?0:j,true);if(narrow())$('right').classList.add('open')}
function plotFrame(id,xmin,xmax,ymin,ymax,unit,axis){
 let cv=$(id),g=cv.getContext('2d'),w=cv.width,h=cv.height;
 let x=v=>75+(w-110)*(v-xmin)/(xmax-xmin),y=v=>h-77-(h-130)*(v-ymin)/(ymax-ymin);
 g.fillStyle='#06101e';g.fillRect(0,0,w,h);
 g.textAlign='left';g.font='20px system-ui';g.fillStyle='#b4c8dd';g.fillText(unit,18,30);g.textAlign='center';g.fillText(axis,w/2+16,h-14);
 for(let k=0;k<=4;k++){
 let v=ymin+(ymax-ymin)*k/4;g.strokeStyle='#203348';g.beginPath();g.moveTo(75,y(v));g.lineTo(w-35,y(v));g.stroke();g.textAlign='right';g.fillText(fmt(v,ymax<=3?2:0),67,y(v)+7);
 let u=xmin+(xmax-xmin)*k/4;g.textAlign='center';g.fillText(fmt(u,xmax===1?2:xmax<100?1:0),x(u),h-47)
 }
 function line(pts,c,w=3){g.beginPath();for(let [a,b] of pts)g.lineTo(x(a),y(b));g.lineWidth=w;g.strokeStyle=c;g.stroke()}
 function mark(a,b,e,c,r=4){if(a<xmin||a>xmax)return;line([[a,Math.max(ymin,b-e)],[a,Math.min(ymax,b+e)]],c+'96',2);g.fillStyle=c;g.beginPath();g.arc(x(a),y(b),r,0,7);g.fill()}
 return {x,y,g,line,mark}
}
function diskStudy(){
 disks??=load('rotations');
 let names=Object.keys(disks).sort((a,b)=>!!disks[b][8]-!!disks[a][8]||a.localeCompare(b));
 tab('<div class=row><button onclick="study(34)">Gravity relation</button><select id=galaxy aria-label="Galaxy">'+names.map(k=>opt(k,k+(disks[k][8]?'  ·  photo':''))).join('')+'</select><button id=galNext>Next galaxy →</button><button onclick="galaxyMap(discKey)">Locate in 3D</button></div><div id=portrait></div><div class=ey>Orbital speed at each radius</div><canvas id=curve width=880 height=430 aria-label="Rotation curve by radius"></canvas><p><span style="color:#86ead9">● Measured speed</span> &nbsp; <span style="color:#ffca81">━ Stars + gas</span> &nbsp; <span style="color:#c3cedd">│ Selected radius</span></p><label class=line>Radius<input type=range id=ringIndex style="width:55%" min=0 value=0><b id=gr></b></label><label class=line>Disk mass / light<input type=range id=massLight min=20 max=100 step=5 value=50 style="width:40%"><b id=ml></b></label>','');
 $('galaxy').value=discKey;
 function change(){
 discKey=$('galaxy').value;let q=disks[discKey];
 html('portrait',q[8]?'<img style="max-height:284px;width:100%;object-fit:contain;background:#040813" alt="Optical field around '+discKey+'" src="'+q[8]+'"><small>DESI Legacy Surveys · '+fmt(q[9],1)+'′ field · display colors and imaging artifacts vary</small>':'<p>Rotation data only. No image selected for this galaxy.</p>');
 $('ringIndex').max=q[7].length-1;$('ringIndex').value=q[7].length-1;
 update()
 }
 function update(){
 let [D,i,Q,m,ok,gap,holds,rows]=disks[discKey],a=+$('massLight').value/100,j=+$('ringIndex').value;
 let sq=x=>x*Math.abs(x),vb=rows.map(r=>sq(r[3])+a*sq(r[4])+1.4*a*sq(r[5])),vbv=vb.map(v=>Math.sign(v)*Math.sqrt(Math.abs(v)));
 let max=Math.ceil(Math.max(...rows.map(z=>z[1]+Math.min(z[2],z[1]*.25)),...vbv)*1.12/10)*10,min=Math.min(0,Math.floor(Math.min(...vbv)/10)*10);
 let h=plotFrame('curve',0,rows.at(-1)[0],min,max,'km / s','Radius from center  ·  kpc');
 let [r,v,e,gas]=rows[j];
 h.line(rows.map((z,j)=>[z[0],vbv[j]]),'#ffca81',3.5);h.line([[r,min],[r,max]],'#bed1ea99',2);
 rows.forEach(([u,t,f],k)=>h.mark(u,t,f,k===j?'#ffffff':'#86ead9',k===j?7:4));
 txt('ml',a.toFixed(2));txt('gr',fmt(r)+' kpc');
 html('rhs',rarPanel(r,v,vb[j])+'<div class=ey>SPARC · '+rows.length+' measured radii</div><h2>'+discKey+'</h2>'+stat('Distance',fmt(D)+' Mpc')+stat('Inclination · quality',fmt(i,1)+'° · Q'+Q)+stat('Neutral hydrogen',fmt(m,3)+' billion M☉')+'<h3>At '+fmt(r)+' kpc</h3>'+stat('Measured circular speed',fmt(v,1)+' ± '+fmt(e,1)+' km/s')+stat('Stars + gas prediction',vb[j]>=0?fmt(vbv[j],1)+' km/s':'Outward net term')+stat('Radial acceleration',fmt(v*v*3.24077929e-2/r,2)+' pm/s²')+stat('Acceleration gap',fmt(100*(1-vb[j]/(v*v)),1)+'%')+stat('One orbit at this speed',fmt(6143.65*r/v,1)+' million yr')+'<p>Compare the measured acceleration with the Newtonian prediction from gas and starlight. The gap depends on distance, tilt and the mass assigned to stars. It cannot by itself determine how much dark matter is present.</p><h3>Outer three radii · fixed test</h3>'+(ok?stat('Median gap at M/L = 0.5',fmt(gap*100,1)+'%')+stat('Excess in stronger test',holds?'All three':'Fewer than three'):'<p>Excluded by quality, tilt or speed cuts.</p>')+'<p>113 of 127 qualifying galaxies retain excess speeds at all three radii in the stronger test.</p><details><summary>How the test works</summary><p>Require Q1 or Q2, inclination ≥30°, positive modeled contribution and speed errors ≤10%. Model squared speeds sum the signed squared contributions. Disk mass-to-light is in solar units at 3.6 μm. The bulge uses 1.4× this value. Negative signed square roots on the plot denote outward forces.</p><p>The stronger test raises disk M/L to 0.8, increases distance and inclination by one reported error each, caps inclination at 90°, and reduces speeds by their quoted errors. This is a sensitivity test. The slider above changes only stellar mass.</p><a href="https://astroweb.case.edu/SPARC/">SPARC · Lelli, McGaugh &amp; Schombert</a><br><a href="https://www.legacysurvey.org/acknowledgment/">Legacy Surveys credits</a></details>'+(discKey==='NGC3109'||discKey==='NGC0300'?'<button onclick="level(3,\''+(discKey==='NGC3109'?'NGC 3109':'NGC 300')+'\')">Compare Local Group record</button>':''))
 }
 $('galNext').onclick=()=>{$('galaxy').selectedIndex=($('galaxy').selectedIndex+1)%names.length;change()};
 $('galaxy').onchange=change;$('ringIndex').oninput=$('massLight').oninput=update;change()
}
function echoStudy(){
 evData??=load('event');
 tab('<div class=ey>Hubble · MACS J1149.5+2223</div><img alt="Hubble image comparing October and December 2015 at the position of SX" src="'+evData.pic+'"><p>An extra image of the same supernova appeared at the circled position. Compare October 30 with December 11, 2015. NASA, ESA and P. Kelly.</p><div class=row><select id=wave aria-label="Hubble filter"><option>F125W</option><option>F160W</option><option>F105W</option></select><button id=unshift>As observed</button><button id=shift>Align SX</button></div><canvas id=echo width=880 height=426></canvas><p><span style="color:#86ead9">● S1</span> &nbsp; <span style="color:#ffca81">● SX</span> &nbsp; Vertical bars show catalog errors.</p><label class=line>Shift SX earlier<input type=range id=lag max=450 min=0 value=0 style="width:46%"><b id=lagLabel></b></label><label><input type=checkbox id=boost> Correct SX brightness for comparison</label>','<div class=ey>Light travel · observed event</div><h2>One explosion, five images</h2><p>Light took different paths through the gravity of a foreground galaxy cluster. Slide the later SX observations back in time to compare them with S1.</p>'+stat('Published delay','376.0 (+5.6 / −5.5) d')+stat('This fit','377 days')+stat('Eight choices of curve','376–379 days')+'<div id=fitinfo></div><h3>Fit across trial delays</h3><canvas id=score width=700 height=340></canvas><p>Lower values mean closer agreement. The vertical line marks the selected delay when it is in range.</p><details><summary>Data and method</summary><p>The catalog contains 805 brightness measurements. We fit 150 S1 and SX points in F125W and F160W with shared cubic splines per band and separate relative amplitudes. For each delay we compare the median increase in weighted squared residuals across eight knot choices. Their range describes sensitivity, not a confidence interval. The published value was known in advance. F105W is shown for context. All plotted fluxes use the machine-readable table scale.</p><a href="https://arxiv.org/abs/2305.06377">Kelly et al. 2023</a> · <a href="https://esahubble.org/images/heic1525a/">Hubble release</a></details><h3>Catalog directions</h3><p>Open a sightline in the deep map. All five share the host redshift of approximately 1.49.</p>'+evData.im.map(([n,x,y,s])=>'<button class=plotbutton onclick="level(5,\'Refsdal · '+n+'\')">'+n+' · '+fmt(s,2)+'″ from S1</button>').join(' '));
 function update(){
 let band=$('wave').value,L=+$('lag').value,k=$('wave').selectedIndex,ratio=k===2?1:evData.ratio[77][k];
 $('boost').disabled=k===2;
 let b=$('boost').checked&&k!==2?ratio:1;
 let rows=evData.lc.filter(r=>['SX','S1'].includes(r[0])&&r[1]===band&&r[2]>=56975).map(([n,f,t,v,e])=>[n,t-(n==='SX'?L:0),v/(n==='SX'?b:1),e/(n==='SX'?b:1)]);
 let h=plotFrame('echo',L<240?56900:56800,L<240?57800:57500,-.2,1,'Catalog flux'+(b!==1?'  ·  SX scaled':''),'Modified Julian day');
 for(let [n,x,y,e] of rows)h.mark(x,y,e,n==='S1'?'#86ead9':'#ffca81',4.5);
 txt('lagLabel',L+' days');
 let q=plotFrame('score',300,450,0,Math.ceil(Math.max(...evData.score.map(r=>r[1]))/20)*20,'Relative cost','Trial delay  ·  days');
 q.line(evData.score,'#86ead9',3);if(L>=300)q.line([[L,0],[L,Math.max(...evData.score.map(r=>r[1]))]],'#ffca81',3);
 html('fitinfo',stat('SX / S1 at 377 d',k===2?'Outside fit':fmt(ratio,3))+stat('Cost above best',L>=300?fmt(evData.score[L-300][1]-evData.score[77][1],3):'Scan 300–450 d')+'<p class=warn>The light-curve window follows the delay. Early baseline points and late tails outside it remain in the database.</p>')
 }
 $('wave').onchange=$('lag').oninput=$('boost').onchange=update;$('shift').onclick=()=>{$('lag').value=377;if($('wave').selectedIndex===2)$('wave').selectedIndex=0;$('boost').checked=true;update()};$('unshift').onclick=()=>{$('lag').value=0;$('boost').checked=false;update()};update()
}
function checkImages(model){
 aud??=load('audit');let [t,u,s]=aud.s[['extra','cats','glafic'][model]],q=t.find(r=>r[0]==sys);
 let show='<h3>Does the model reproduce the images?</h3>'+stat('Nearby solutions',q[1]+' / '+q[2])+stat('Image offset RMS',q[4]==null?'Incomplete':fmt(q[4],3)+'″')+stat('Delay at solved positions',q[3]==null?'Withheld':fmt(q[3],1)+' days')+'<p class=warn>For the mean source position, search within 2″ of each image for distinct solutions of the lens equation. A missing match can reflect the model, assumed source or search boundary.</p>';
 if(sys==='39'){
 let rms=Math.sqrt(u.reduce((s,v)=>s+v[4]**2,0)/3);
 show+='<h3>System 39 · Refitting the source</h3><p>Allow the source to move in two dimensions. Minimize the total squared image offsets while requiring all three light paths to reach it.</p>'+stat('Refit offset RMS',fmt(rms,3)+'″')+stat('Refit first to last',fmt(Math.max(...u.map(r=>r[3])),1)+' days')+stat('CATS 4.1 vs GLAFIC','528 days apart')+'<canvas id=offsets width=640 height=305></canvas><p class=warn>Gold centers mark published positions in three separate 1.2″ boxes. Teal points show the fitted positions. North is up and east is left. Changing the interpolation from linear to cubic in both map directions changes the 528-day gap to 529 days. The much shorter delay between 39.1 and 39.2 remains sensitive to that choice. These are model estimates for a hypothetical flash. The large sky map still shows the original back-projection.</p><details><summary>Try a one-dimensional source shift</summary><p>From the mean of three source estimates (0%) toward the mean of 39.1 and 39.2 (100%). The slider can go slightly beyond that point. This scan is separate from the two-dimensional refit.</p><input type=range min=0 max=120 value=100 id=fold style="width:100%" aria-label="Source shift"><div id=foldtext></div></details>'
 }
 $('rhs').insertAdjacentHTML('afterbegin',show);
 if(sys!=='39')return;
 let g=$('offsets').getContext('2d');g.fillStyle='#050d1b';g.fillRect(0,0,640,305);g.textAlign='center';g.font='21px system-ui';
 u.forEach(([n,x,y,d,r],j)=>{let a=110+j*210;g.strokeStyle='#31475f';g.strokeRect(a-95,48,190,190);g.fillStyle='#dae6f6';g.fillText(n,a,32);g.fillText(fmt(r,3)+'″',a,277);g.beginPath();g.moveTo(a,143);g.lineTo(a+158*x,143-158*y);g.strokeStyle='#79b9c9';g.lineWidth=2;g.stroke();for(let [p,q,c] of [[a,143,'#ffca81'],[a+158*x,143-158*y,'#86ead9']]){g.beginPath();g.arc(p,q,7,0,pi*2);g.fillStyle=c;g.fill()}});
 $('fold').oninput=()=>{let j=+$('fold').value,[k,dt,r]=s[j];html('foldtext',stat('Source shift',j+'%')+stat('Matched images',k+' / 3')+stat('First to last',dt==null?'Withheld':fmt(dt,1)+' days')+stat('Image offset RMS',r==null?'Incomplete':fmt(r,3)+'″'))};$('fold').oninput()
}
function sendLight(){
 stop();if(narrow())$('right').classList.remove('open');
 let target=points[chosen],a=points[3].p.slice(),b=target.p.slice();
 flash={start:performance.now(),a,b,duration:Math.max(2600,Math.min(7200,Math.hypot(...b.map((v,k)=>v-a[k]))*225)),seconds:499.00478384*Math.hypot(...b.map((v,k)=>v-a[k]))};queue()
}
function pulse(){
 let {start,a,b,duration,seconds}=flash,t=clamp((performance.now()-start)/duration,0,1);
 let q=u=>project(a.map((v,k)=>v*(1-u)+b[k]*u));
 path(Array.from({length:101},(_,j)=>q(j/100)),'#cde3ff40',2);
 path(Array.from({length:101},(_,j)=>q(t*j/100)),'#9cffe6',2.6);
 let [x,y]=q(t);dot(x,y,13,'#83ffde44');dot(x,y,5,'#f2fffd');ring(x,y,9,'#b8ffeb');
 ctx.font='13px system-ui';ctx.textAlign='center';let tag='Light from Earth   ·   '+fmt(t*seconds/60,2)+' / '+fmt(seconds/60,2)+' min';
 ctx.fillStyle='#0d1b2e';ctx.fillRect(CX-142,H*.72-20,284,32);ctx.fillStyle='#bdffeb';ctx.fillText(tag,CX,H*.72);ctx.textAlign='left';
 if(t<1)queue();else flash=null
}
function flyBy(){
 let a=points[chosen];if(!a||a.vx==null)return;
 let v=[a.vx,a.vy,a.vz],base=a.p.map((p,i)=>p-year*v[i]*1.022712165e-6);
 let t=-base.reduce((s,p,i)=>s+p*v[i],0)/(Math.hypot(...v)**2*1.022712165e-6);
 return [t,Math.hypot(...base.map((p,i)=>p+t*v[i]*1.022712165e-6))]
}
function pass(){
 let t=flyBy()[0];$('epoch').value=Math.round(t);$('epoch').oninput({target:$('epoch')});if(narrow())$('right').classList.remove('open');home();zoom=2.8;queue()
}
