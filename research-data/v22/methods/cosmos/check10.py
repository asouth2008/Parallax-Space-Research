from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.getenv('CHROMIUM','/tmp/chromium'),args=['--no-sandbox','--enable-precise-memory-info'])
 for w,h in [(1360,1030),(380,796)]:
  p=b.new_page(viewport=dict(width=w,height=h));errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(3600)
  p.goto(Path('../Parallax.html').resolve().as_uri());ev=p.evaluate;c=p.click
  def shot(n):
   p.wait_for_timeout(220)
   print(n,w,ev('[document.body.scrollWidth, Math.round(performance.memory.usedJSHeapSize/1e6)]'),errors,flush=True)
   p.screenshot(path='ten'+str(w)+n+'.jpg',quality=84)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');ev('openField(33)');shot('exp')
  p.select_option('#photRad','16');p.select_option('#chipTen','1');ev('trackId=111;study(33)');shot('exp2')
  ev('study(34)');shot('gal');c('#narrowGal');ev('ml10.value=10;ml10.oninput()');c('#findTen');shot('mass')
  ev('openField(35)');shot('red');c('#redAp');c('#redWide');shot('full');c('#hLocate');shot('loc');assert 'Hα' in p.inner_text('#detail') or 'Hα' in ev("document.querySelector('#detail').textContent")
  ev("openPlanets('HD 80606')");c('#nearTen');shot('planet');assert '0.03138' in p.inner_text('#ins10')
  c('#farTen');assert '0.88922' in p.inner_text('#ins10');c('#runWorld');p.wait_for_timeout(250);c('#runWorld');assert ev('+$("planetTime").value>0')
  ev("openPlanets('TRAPPIST-1')");shot('trap');ev('go(0);scale(0);choose(3)');shot('earth')
  ev("go(0);scale(1)");c('#showShell');shot('light');assert '1,378' in p.inner_text('#caption')
  ev("$('shellRange').value=10;$('shellRange').oninput({target:$('shellRange')})");assert '12 catalog' in p.inner_text('#caption')
  c('#showShell');ev("openPlanets('Proxima Cen')");assert 'Elapsed orbits' in p.inner_text('#rhs')
  ev('lightFromHost()');shot('proxi')
  p.close()
 b.close()
