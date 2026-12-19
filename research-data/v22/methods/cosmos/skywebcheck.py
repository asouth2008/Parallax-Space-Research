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
 print(ev("[points[3].name,document.getElementById('joinSky').getBoundingClientRect().x]"))
 c('#joinSky');test('fields');c('#midIR');test('cloud')
 c('#sector1');pg.select_option('#skySelect',value='92');test('flows')
 c('#sector2');test('deep');c('#flyDeep');test('linked');assert ev('points.length===54536&&points[chosen].name==="COSMOS 452485"')
 ev("goSky(2,'COSMOS 452485')");c('.skyVisit');pg.locator('#file').set_input_files('../Sky-data.zip')
 pg.wait_for_selector('#detect h2',timeout=8000);print(pg.inner_text('#detect')[:100]);test('exact');assert '2129' in pg.inner_text('#detect')
 ev('goSky(0)');c('.skyVisit');pg.wait_for_selector('#detect h2');test('exactcliff')
 ev("openPlanets('Proxima Cen')");test('heating');assert 'Light time at a' in pg.inner_text('#rhs')
 ev("level(5,rowObjects(load('nebulae'))[0].Unique_ID)");test('lines');assert 'pixel extractions' in pg.inner_text('body')
 ev('openField(8)');test('rar')
 ev("level(0,'Earth')");test('home');assert 'Solar flux' in pg.inner_text('body')
 pg.set_viewport_size({'width':385,'height':790})
 for i in range(3):
  ev('goSky('+str(i)+')');test('fieldm'+str(i));c('#skyNext')
 ev('level(0,"Earth")');test('firstm')
 ev("openField(29)");test("mChain");c("#trialReset");assert "1.4001" in pg.inner_text("#rhs")
 pg.set_viewport_size({"width":1360,"height":940});c("#trialPlus");test("chain");assert "1.8635" in pg.inner_text("#rhs")
 for j in range(7):
  ev("openField(29)");c("[data-trial=\""+str(j)+"\"]");c("#rhs button");pg.wait_for_timeout(120);assert not err,err
 b.close()
