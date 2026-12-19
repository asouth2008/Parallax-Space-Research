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
 test('home');c('text=Explore moons');test('moon');c('#run3');pg.wait_for_timeout(350);c('#run3');assert float(pg.input_value('#scrubber'))>0
 pg.select_option('#parentMoon','Saturn');assert 'Titan' in pg.inner_text('#rhs')
 pg.select_option('#pickMoon','602');assert 'Enceladus' in pg.inner_text('#rhs')
 pg.select_option('#parentMoon','Pluto');test('pluto')
 ev('study(13)');test('gaia');c('#mapG');test('map');c('text=Open Gaia record')
 c('text=GJ 65 A');c('#cnsG');test('gj');c('#detail button:has-text("Gaia-ASOI-08077")')
 ev('study(14)');test('gravity');pg.select_option('#modelHR','early');c('#face3');ev('study(15)');pg.wait_for_function('crabImages.every(i=>i.naturalWidth===2000)');test('crab');c('#vectorC');c('#closeC');test('arrows')
 c('text=Locate in Milky Way');test('disc');assert 'Crab Nebula' in pg.inner_text('#detail')
 pg.set_viewport_size({'width':390,'height':795})
 for j in [12,13,14,15]:
  ev('openField(%s)'%j);test('mobile'+str(j))
 ev('go(0);scale(2)');test('phone')
 print(ev("({gaia:getGaia().length,moons:moonList.length,nearest:getGaia().filter(x=>x.cns).length})"))
