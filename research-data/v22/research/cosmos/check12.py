from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--enable-precise-memory-info'])
 for w,h in [(1440,1100),(380,810)]:
  p=b.new_page(viewport=dict(width=w,height=h));errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(11000)
  p.goto(Path('../Parallax.html').resolve().as_uri());ev=p.evaluate;c=p.click
  def shot(n):
   p.wait_for_timeout(190)
   print(n,w,ev('[document.body.scrollWidth, Math.round(performance.memory.usedJSHeapSize/1e6), performance.getEntriesByType("navigation")[0].loadEventEnd]'),errors,flush=True)
   p.screenshot(path='/tmp/twelve'+str(w)+n+'.jpg',quality=82,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home')
  ev('openField(39)');shot('halo');c('#gcDetail');c('#run12');p.wait_for_timeout(250);c('#run12');assert ev('haloEpoch>0');c('#now12')
  p.select_option('#haloAmp','0');assert '91.69' in p.inner_text('#rhs')
  c('#gcMap');shot('map');assert 'M 92' in ev("$('detail').textContent")
  ev("haloHome('mercer5')");shot('missing')
  ev("haloHome('gran5')");p.select_option('#haloAmp','1');shot('plunge')
  ev('openField(40)');shot('gal');c('#advance12');assert ev('zoomPanel===0');shot('zoom');c('#images12');assert ev('zoomPanel===-1');c('#audit12');shot('audit');c('#band12');p.select_option('#grow12','1');c('#return12');c('#otherPair12');c('#change12');shot('alt');c('#back12');assert ev('lab===37')
  c('#rhs button:has-text("four Webb")');assert ev('lab===40 && bandPair===4')
  ev("shadow12('moon','Pandora')");shot('pan');c('#source12');assert 'Pandora' in p.inner_text('#rhs');c('#shadowLink')
  ev("shadow12('sun','Earth')");shot('earth');ev("shadow12('exo','WD 1856+534 b')");shot('wd')
  ev("openPlanets('TRAPPIST-1')");c('#transit12');shot('exo')
  ev("go(0);scale(2);scale(5);openField(37)");shot('regression');p.close()
 b.close()
