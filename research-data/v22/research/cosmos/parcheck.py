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
 ev('lookBack(4449)');test('ep');c('#fieldShift summary');assert '44 / 10,000' in pg.inner_text('#rhs');c('#newPlate');c('#plateZoom');test('ep2')
 c('#blinkMode');pg.wait_for_timeout(1010);c('#blinkMode')
 for i in ev('plateNames'):
  pg.select_option('#plateStar',str(i));pg.select_option('#plateCut','4');pg.select_option('#plateCut','7');c('#newPlate')
  if i==5218:assert 'Rejected' in pg.inner_text('#rhs')
 pg.select_option('#plateStar','4449');c('#intoMap');test('bam');assert ev('points.filter(r=>r.vx!=null).length===3048&&points[chosen].id==4449')
 ev('nearbyView(5362,true)');test('passage');assert ev('year===82545')
 ev('openField(24)');test('sunt');pg.select_option('#coreCut','55');c('#coreNext');c('#coreMarks');c('#coreMarks');pg.select_option('#coreTrack','Dec B');c('#corePrev');test('sunt2')
 pg.set_viewport_size({'width':380,'height':830});test('msunt');ev('lookBack(723)');test('mep');c('#intoMap');test('mbam')
 b.close()
