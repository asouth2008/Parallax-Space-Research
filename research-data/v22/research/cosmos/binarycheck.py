from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1360,'height':940});err=[];pg.on('pageerror',lambda e:err.append(str(e)))
 pg.set_default_timeout(4000);pg.goto(Path('../Parallax.html').resolve().as_uri())
 def test(n):
  pg.wait_for_timeout(130);pg.screenshot(path='mqa'+n+'.jpg',quality=84)
  print(n,pg.evaluate('[document.body.scrollWidth,innerWidth]'),err,flush=True)
  assert not err and pg.evaluate('document.body.scrollWidth<=innerWidth') and 'NaN' not in pg.inner_text('body')
 def ev(code):return pg.evaluate(code)
 def c(v):pg.click(v)
 ev('openBinary(5217)');test('spike');c('#bWings');c('[data-plate="2"]');test('spikeraw');c('#binOrbit');c('#bTilt');test('o61')
 ev('openBinary(4001)');test('depth618');ev('binVel.value=198;binVel.oninput({target:binVel});binYear.value=2050;binYear.oninput({target:binYear})')
 assert abs(ev('parseFloat(document.querySelector("#depOut .stat:nth-child(2) b").textContent)')-.617)<.001
 c('#binOrbit');test('bigfit');c('#binPhotos');test('unresolved')
 for i in ev('binaries().orbits.map(v=>v.id)'):
  pg.select_option('#binSelect',str(i));c('#binOrbit');c('#bSky');c('#binPhotos')
  if i==89:test('gj15')
 ev('openField(27)');test('conflict');c('[data-rv="2180"]');assert '10.248' in pg.inner_text('#rhs')
 ev('testSpeed(2965)');test('alt');assert ev('year===10000&&Math.abs(points[chosen].rv+16.82944)<.001')
 c('#sysSwitch');assert ev('Math.abs(points[chosen].rv+29.16)<.001')
 ev('nearbyView(4001)');c('#accelView');test('accel');assert ev('points.filter(r=>r.anom?.chi2>=11.8).length===361')
 c('#moving');assert ev('!accelView&&starMotion')
 pg.set_viewport_size({'width':380,'height':830})
 ev('openBinary(5217)');test('mspike');ev('openBinary(4001)');test('m618');ev('openField(27)');test('mcr');ev('nearbyView(4001)');ev("$('right').classList.remove('open')");test('mgrid')
 b.close()
