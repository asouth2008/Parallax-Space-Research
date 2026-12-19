const plot=$('plot'),pg=plot.getContext('2d');
let archive=null,chunk=null,token=0,P=[],dz=1,ox=0,oy=0,flags=false,row=-1,sel=-1,lastObs=0,focus=null;
function uniq(v){return [...new Set(v)]}
function openCat(){
 if(!$('region').options.length){
 html('region',uniq(obs.map(x=>x.field)).map(k=>opt(k,k)).join(''));$('region').value='LMC';
 $('region').onchange=()=>{focus=null;bands()};$('band').onchange=exposures;$('exposure').onchange=readCat;bands()
 }else if(!chunk)readCat()
}
function bands(){let f=$('region').value;html('band',uniq(obs.filter(e=>e.field===f).map(o=>o.band)).sort().map(b=>opt(b,b)).join(''));if(f==='LMC'||f==='Galactic Center')$('band').value='F146';else $('band').value=f==='COSMOS'?'F158':'F213';exposures()}
function exposures(){let f=$('region').value,b=$('band').value;
 let z=obs.map((e,i)=>[e,i]).filter(([e])=>e.field===f&&e.band===b).sort(([x],[y])=>x.time.localeCompare(y.time));
 html('exposure',z.map(([e,i])=>opt(i,e.time.slice(0,19).replace('T',' ')+' · '+e.name.split('_')[3].slice(-6))).join(''));
 if(f==='LMC'&&b==='F146')$('exposure').value=obs.findIndex(r=>r.time==='2026-11-29T23:22:44.759');
 readCat()
}
function findDetection(ra,dec){go(2);focus=[ra,dec];$('region').value='LMC';bands()}
$('file').onchange=e=>{let f=e.target.files[0];if(!f)return;archive=null;if(![385778262,454476904,460390928].includes(f.size)){txt('bundle','This file does not match the 414-catalog Sky-data.zip.');return}archive=f;readCat()};
async function readCat(){
 let id=++token;chunk=null;P=[];row=-1;sel=+$('exposure').value;let o=obs[sel];if(!o)return;
 html('obsmeta','<div class=ey>Roman · '+o.band+'</div><h2>'+fmt(o.n)+' detections</h2>'+stat('UTC mean',o.time.slice(0,19).replace('T',' '))+stat('Program',+o.name.slice(1,6))+'<p class=warn style="overflow-wrap:anywhere">'+o.name+'</p><a href="https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='+encodeURIComponent(o.name)+'">Original MAST catalog ↗</a>');
 html('detect','');dz=1;ox=0;oy=0;paintCat();
 if(archive&&sel>=363&&archive.size!==460390928){txt("bundle","This frame needs the full 414-catalog Sky-data.zip.");return}
 if(archive&&sel>=301&&archive.size===385778262){txt('bundle','This frame needs the expanded 363-catalog Sky-data.zip.');return}
 if(!archive){txt('bundle','No data attached. The map and field research work independently.');return}
 try{
 txt('bundle','Loading one catalog…');let data=archive.slice(o.start,o.start+o.size).stream().pipeThrough(new DecompressionStream('deflate-raw'));
 let buf=await new Response(data).arrayBuffer();if(id!==token)return;
 let n=o.n;if(buf.byteLength!==n*64)throw Error('Catalog size mismatch');
 let a=[new Float64Array(buf,0,n),new Float64Array(buf,n*8,n)];
 for(let j=2;j<14;j++){let type=[2,8,9,10].includes(j)?Int32Array:Float32Array;a.push(new type(buf,n*(8+j*4),n))}
 let X=Array.from(a[0]).filter(Number.isFinite),Y=Array.from(a[1]).filter(Number.isFinite);
 let x=(Math.min(...X)+Math.max(...X))/2,y=(Math.min(...Y)+Math.max(...Y))/2,k=3600*cos(y*rad);
 chunk={a,x,y,k,n};let nearest=Infinity;
 for(let j=0;j<n;j++){
 let u=(x-a[0][j])*k,v=(y-a[1][j])*3600;
 P.push([u,v,j]);if(focus){let ds=Math.hypot((focus[0]-a[0][j])*k,(focus[1]-a[1][j])*3600);if(ds<nearest){nearest=ds;row=j}}}
 txt('bundle','Loaded '+fmt(buf.byteLength/1048576,1)+' MiB from the local archive.');
 if(focus&&nearest<.2){dz=18;ox=-P[row][0]*dz*3;oy=-P[row][1]*dz*3;detailRow(row)}else{row=-1;if(focus)txt('detect','No centroid within 0.2″ of this position.')}
 paintCat()
 }catch(err){txt('bundle','This browser could not read the data. Use a current browser or the Python reader in the ZIP. '+err.message)}
}
function paintCat(){
 pg.fillStyle='#040914';pg.fillRect(0,0,900,900);
 if(!chunk){
 pg.textAlign='center';pg.fillStyle='#93d8d0';pg.font='27px system-ui';pg.fillText('Attach Sky-data.zip to plot this catalog',450,443);pg.font='21px system-ui';pg.fillStyle='#97b0c9';pg.fillText('RA and declination  /  no assumed depth',450,487);return}
 let a=chunk.a;
 pg.fillStyle='#b7e4ffbc';for(let [x,y,j] of P){
 if(flags&&(a[8][j]||a[9][j]||a[10][j]))continue;
 x=450+ox+x*dz*3;y=450+oy+y*dz*3;if(x<0||x>900||y<0||y>900)continue;
 let r=clamp(Math.log10(Math.max(1,a[3][j]||1))*.7-.7,1,5)*Math.pow(dz,.19);pg.fillRect(x-r/2,y-r/2,r,r)}
 if(row>=0){let [x,y]=P[row];pg.strokeStyle='#ffae5f';pg.lineWidth=2;pg.beginPath();pg.arc(450+ox+x*dz*3,450+oy+y*dz*3,14,0,pi*2);pg.stroke()}
 let s=dz<3?20:dz<15?5:dz<50?1:.25;pg.fillStyle='#b2f6e2';pg.fillRect(26,864,s*3*dz,3);pg.textAlign='left';pg.font='20px system-ui';pg.fillText(s+'″',26,855)
}
function detailRow(i){
 let a=chunk.a;row=i;html('detect','<h2>Label '+a[2][i]+'</h2>'+stat('RA',fmt(a[0][i],7)+'°')+stat('Dec',fmt(a[1][i],7)+'°')+stat('PSF · nJy',fmt(a[3][i])+' ± '+fmt(a[4][i]))+stat('Kron · nJy',fmt(a[11][i])+' ± '+fmt(a[12][i]))+stat('Neighbor',fmt(a[7][i],3)+'″')+stat('FWHM',fmt(a[13][i],3)+'″')+stat('Warning · image · PSF flags',[8,9,10].map(k=>a[k][i]).join(' / '))+'<p class=warn>Labels are local to one catalog. Choose another epoch to check the nearest centroid within 0.2″. The match is positional only.</p>');focus=[a[0][i],a[1][i]]
}
function magCat(f){let n=clamp(dz*f,.7,200);ox*=n/dz;oy*=n/dz;dz=n;paintCat()}
drag(plot,(x,y)=>{ox+=x*900/plot.clientWidth;oy+=y*900/plot.clientHeight;paintCat()},(x,y)=>{if(!chunk)return;let q=-1,d=30,a=chunk.a;
 for(let [u,v,i] of P){if(flags&&(a[8][i]||a[9][i]||a[10][i]))continue;let dd=Math.hypot(450+ox+u*3*dz-x*900/plot.clientWidth,450+oy+v*3*dz-y*900/plot.clientHeight);if(dd<d){d=dd;q=i}}if(q>=0){detailRow(q);paintCat()}},magCat);
$('origin').onclick=()=>{dz=1;ox=oy=0;row=-1;focus=null;html('detect','');paintCat()};
$('clean').onclick=()=>{flags=!flags;$('clean').classList.toggle('on',flags);paintCat()};
$('bigger').onclick=()=>magCat(1.75);$('smaller').onclick=()=>magCat(1/1.75);
html('credits',`<div class=ey>PARALLAX / SKY ATLAS</div><h1>What the map can tell us</h1>
<h2>How the observations connect</h2>
<p><button onclick="goSky(0)">Connected sky</button> aligns NASA Roman WFI images with the <a href="https://archive.stsci.edu/hlsp/jwst-ero">Webb early release observations</a>, <a href="https://doi.org/10.3847/1538-3881/ad51fc">Crompvoets et al.</a> candidates, <a href="https://arxiv.org/abs/1502.04711">Bally et al.</a> motions, Gaia DR3 and the <a href="https://cosmos.astro.caltech.edu/page/specz">COSMOS spectroscopic compilation</a>. They cover different fields. Colors show separate filters in Carina and display tints for single bands elsewhere. A black pixel can be masked. Webb and Roman observations can differ by years, filter response, resolution and calibration.</p>
<p>In Carina, two early release files served identical science arrays. The 11.3 μm layer uses calibrated observation jw02731-o002_t017_miri_f1130w instead. Catalog positions use mutual neighbors and a second-neighbor cut. Shift tests measure chance alignment under displaced skies. They give no individual probability of identity. Spectroscopic redshift, distance and source association have separate uncertainties. The 470 COSMOS points trace a narrow survey field. Its shape reflects how we observed the sky.</p>
<p><button onclick="openField(29)">Distance effects</button> lets you test physical dependencies while the original values stay fixed. Sky-research.zip contains sky.sqlite, original catalog references, source hashes, calculation code, rejected matches where available, the control results and a guide to assumptions in README.md. The sky_evidence view indexes repeated perspectives on objects. Its row count cannot be used as a count of unique sources.</p>
<p>Drag to rotate the view. Shift-drag to pan on a computer. Pinch or scroll to change magnification. Search within a scale, then select a name to center it. On a phone, tap the object button to inspect it. The six views change scale independently. Positions use three spatial coordinates projected orthographically. An object’s apparent size is a marker.</p>
<div class=panel><h2>Motion, past light and forecasts</h2>
<p><button onclick="openField(23)">Solar rotation</button> Sunspot centers use 18 NASA SDO/HMI images. A spherical projection corrects the viewing angle. Earth’s position approximates the observatory. Sidereal motion includes the change in the observer’s heliographic longitude. The last point is held out of each prediction fit, with feature identity chosen after inspection. Violet diamonds are forecasts. The Sun can change during light travel.</p>
<p><button onclick="openField(19)">SN 1987A</button> Six Hubble panels and a Webb composite show different stages and wavelengths. The Webb angular scale comes from its embedded metadata. The approximate distance assumes that UV and infrared measurements describe the same ring. The echo delay comes from unequal light paths.</p>
<p><button onclick="openField(21)">Supernova hosts</button> and <button onclick="openField(22)">Cosmic distances</button> use <a href="https://github.com/PantheonPlusSH0ES/DataRelease" target=_blank rel=noopener>Pantheon+ and SH0ES</a>. The paper reports 1,550 supernovae. The 1,701 table rows contain 1,543 distinct labels and give 1,533 display groups after joining records within 2 arcsec, 10 days and 0.002 in heliocentric redshift. The 232 possible host links use a nearest 2MASS galaxy within 40 arcsec and a velocity difference below 500 km/s. The distances inferred from redshift and brightness have different definitions. The narrow sky directions reflect survey selection.</p>
<p><button onclick="openField(20)">Asteroid gaps</button> uses the <a href="https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html" target=_blank rel=noopener>JPL Small-Body Database</a>. Small bodies move on two-body orbits using their individual reference epochs. Positions omit perturbations, observer corrections and light delays. Use JPL Horizons for precise predictions.</p></div>
<div class=panel><h2>Depth, spectra and planetary globes</h2>
<p><button onclick="openField(16)">Andromeda</button> matches 28 published yellow markers on the <a href="https://science.nasa.gov/asset/hubble/survey-of-andromedas-satellite-galaxies/" target=_blank rel=noopener>NASA Hubble survey graphic</a> to the <a href="https://github.com/apace7/local_volume_database" target=_blank rel=noopener>Local Volume Database</a>. The three-dimensional sample follows the M31 host and Savino et al. 2022 distance flags. The two samples overlap at 26 objects. Each pair uses the exact angular chord and catalog distances. Plane depth is the M31 distance minus the satellite distance times the cosine of its angular offset. The asymmetry was known before this analysis.</p>
<p><button onclick="openField(17)">Webb spectra</button> uses 1,488 transmission values from the NASA Exoplanet Archive for WASP-39 b. The separate index lists 1,898 spectra for 293 names, with 292 names matching the planet table. Spectra differ in binning and processing. The line between reference bands is a local comparison only.</p>
<p><button onclick="openGlobe(3)">Globe studio</button> draws one body at a time. Positions, rotation angles, cloud cover and phase in this view are illustrative. Surface textures and Saturn ring opacity adapted from <a href="https://www.solarsystemscope.com/textures/" target=_blank rel=noopener>Solar System Scope</a> under <a href="https://creativecommons.org/licenses/by/4.0/" target=_blank rel=noopener>CC BY 4.0</a>. Mean and equatorial radii and gravity come from JPL. Large tables use fflate 0.8.2 by Arjun Barrett under the MIT license.</p></div>
<div class=panel><h2>Position, velocity and time</h2>
<p><b>Solar System.</b> The date is at 00:00 UTC, an approximation to the time convention in the <a href="https://ssd.jpl.nasa.gov/planets/approx_pos.html">JPL elements</a> for 1800–2050. The accelerated clock advances five days per tick. Log spacing compresses distances. Switch to linear AU for orbit ratios. The sky backdrop is decorative. Planet sizes, spin, rings and lighting are illustrative. Sphere textures from <a href="https://www.solarsystemscope.com/textures/">Solar System Scope</a>, resized, projected and shaded under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
<p><b>Binary motion.</b> The <a href="https://www.astro.gsu.edu/wds/orb6/orb6.html">Sixth Orbit Catalog</a> gives relative orbits. The <a href="https://doi.org/10.3847/1538-4365/abf93c">Hipparcos–Gaia Catalog of Accelerations</a> compares proper motions across epochs. Gold markers in Acceleration mode pass the published screening cut. Gaia DR4 orbit and acceleration fits are linked by ID and position. Models use short arcs and can fit the sky while giving implausible depths. The research record includes all failed image checks and model assumptions.</p>
<p><b>Stars.</b> The <a href="https://arxiv.org/abs/2211.01449">CNS5 catalog</a> supplies parallaxes, proper motions and available radial velocities. <a href="https://gea.esac.esa.int/archive/">Gaia DR3</a> fills 1,462 missing velocities after position and quality checks. <a href="https://archive.stsci.edu/dss/">DSS plates</a> from STScI and ESO provide an image check. Motion during light travel is a first-order projection. See the research notes for the selection and uncertainties. Coordinates beyond the Solar System use Galactic axes with the Sun at the origin. Distance is 1000 divided by parallax in milliarcseconds. The slider offsets each catalog epoch by the same number of years. Motion uses constant space velocity in a common frame. Select 3D speeds to keep only the 3,048 entries that supply all three components. No orbital acceleration, binary model or uncertainty propagation is included.</p>
<p><b>The Milky Way.</b> Blue points mark 1,867 <a href="https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/640/A1">Cantat-Gaudin et al. open clusters</a>. Gold marks 3,398 <a href="https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/278/57">Skowron et al. Cepheids</a> with WISE distances under 35 kpc and reported fractional errors under 20%. Guide rings use an approximate center 8.2 kpc toward Galactic longitude zero. The next scale uses <a href="https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/144/4">McConnachie’s galaxy catalog</a>, including objects outside the Local Group.</p>
<h2>Looking farther back</h2>
<p>The <a href="https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/199/26">2MASS Redshift Survey</a> layer uses cz from 1,000 to 20,000 km/s. The deep view includes <a href="https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=VII/289">SDSS DR16Q</a> at z 2.9–7.5 in lavender, the <a href="https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/259/20">GOLDRUSH</a> spectroscopic sample, and JADES A–C redshifts in teal. Higher redshift non-JADES markers above z = 4 are amber. Distances and lookback times use Astropy Planck18. The bright shells and thin beams reflect the chosen redshift ranges and survey footprints. A point marks a catalog row. Repeated measurements can overlap. No full-sky completeness, dark matter map or simultaneous reconstruction is implied.</p>
<h2>Light, gravity and motion</h2>
<p>In the Solar System, select a target and send a signal from the Earth–Moon barycenter. The travel time uses 499.0048 seconds per AU and fixed positions. The animation compresses time. In Nearby stars, use the Ross 248 shortcut or show a selected closest pass within ±100,000 years. Long projections become increasingly uncertain.</p>
<p>Galaxy survey offers a separate SPARC distance scale within the same map. <a href="https://arxiv.org/abs/1606.09251">Lelli, McGaugh and Schombert</a> provided 175 disk rotation curves. Coordinates via VizieR and SIMBAD. <a href="https://www.legacysurvey.org/acknowledgment/">DESI Legacy Surveys</a> optical images are for orientation. Stellar and gas force estimates come from SPARC.</p>
<p><a href="https://arxiv.org/abs/2305.06377">Supernova Refsdal</a> connects five Hubble images to the same event. Trial delays use catalog photometry. In <a href="https://archive.stsci.edu/prepds/frontier/lensmodels/">Abell 2744</a> the delays are hypothetical. The lens test solves for distinct image locations near the catalog positions. See the database for sensitivity to source position, projected mass, deflection and interpolation.</p>
<h2>From light to evidence</h2>
<p><a href="https://jades-survey.github.io/scientists/data.html">JADES DR4</a> supplied 5,190 NIRSpec records. See <a href="https://arxiv.org/abs/2510.01033">Curtis-Lake et al.</a> and <a href="https://arxiv.org/abs/2510.01034">Scholtz et al.</a> for targeting and spectroscopy. The grouping search uses A-quality spectra, z &gt; 1, separation 0.8–12″, projected distance below 50 kpc and a redshift-difference proxy below 500 km/s. A group can form through a chain. Matching positive NIRCam DR5 IDs were consolidated within each group using the strongest [O III] 5007 measurement by signal to noise. The catalog’s placeholder IDs were kept separate. The images are registered for inspection only. These are candidate associations.</p>
<p>The <a href="https://esawebb.org/images/JADES2/">GOODS-S NIRCam image</a> is credited to NASA, ESA, CSA, B. Robertson, B. Johnson, S. Tacchella, M. Rieke, D. Eisenstein and A. Pagan. The <a href="https://esawebb.org/images/weic2205a/">Carina image</a> and <a href="https://esawebb.org/images/ann2301d/">Orion material</a> are from Webb. Roman imaging and tables come from <a href="https://www.stsci.edu/roman/news-and-events/roman-first-images">STScI</a> and <a href="https://mast.stsci.edu/">MAST</a>. Variable searches use OGLE, Gaia DR3, VSX and EROS-2 via the project sites and CDS VizieR. L labels come from the Roman catalog at 2026-11-29 23:22:44.759 UTC.</p>
<p>All core views operate offline. The optional archive contains the per-detection measurements. The accompanying research files retain sources, quality flags, methods and caveats. Blank values remain unknown.</p></div>`)
