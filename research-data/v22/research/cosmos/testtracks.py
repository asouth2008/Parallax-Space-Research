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
 c('#starWatch');test('cosStar');c('#playBlink');pg.wait_for_timeout(920);assert ev("document.querySelector('#historyIndex').value")!='0';c('#playBlink');c('#star111');test('cosSecond')
 c('#lineMap');test('ray');ev('beamOpen(12)');test('quad');assert ev("document.querySelector('#quad').frame.naturalHeight===2424")
 for k in ['high','star','hunt','two']:
  pg.select_option('#groupBeam',k);test('quad'+k);c('#nextBeam')
 ev('seeJet(3)');test('jet');c('#jetAxis');c('#seeRegion');test('jetSpot');assert '7692' in pg.inner_text('#rhs')
 ev("openMoons('Jupiter')");test('tide');assert 'Gravity across' in pg.inner_text('#rhs')
 ev('gravityMap()');test('grav');assert 'Stellar dynamics' in pg.inner_text('#detail')
 ev('level(5,"COSMOS 452485")');test('maincos')
 ev('goSky(2)');test('maincos2')
 pg.set_viewport_size({'width':380,'height':796})
 for i in [30,31,32]:
  ev("openField("+str(i)+")");test('mtrack'+str(i))
 ev("scale(0);go(0)");test('mtrackHome')
 print(err)
 b.close()
