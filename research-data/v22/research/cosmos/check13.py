from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.getenv('CHROMIUM','/tmp/chromium'),args=['--no-sandbox','--enable-precise-memory-info'])
 for w,h in [(1440,1000),(380,810)]:
  p=b.new_page(viewport=dict(width=w,height=h));errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(4500)
  p.goto(Path('../Parallax.html').resolve().as_uri());ev=p.evaluate;c=p.click
  def shot(n):
   p.wait_for_timeout(220)
   print(n,w,ev('[document.body.scrollWidth, Math.round(performance.memory.usedJSHeapSize/1e6), performance.getEntriesByType("navigation")[0].loadEventEnd]'),errors,flush=True)
   p.screenshot(path='/tmp/new13'+str(w)+n+'.jpg',quality=82,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home')
  ev('openField(43)');shot('qso');c('#run13');p.wait_for_timeout(230);c('#run13');assert ev('centerTime13<102')
  c('#mid13');c('#deep13');shot('deep');assert '114356' in ev("$('detail').textContent")
  ev('openField(43)');c('#pairSky13');shot('one');c('#align13');c('#in13');c('#home13')
  p.select_option('#near13','Moon');p.select_option('#family13','group');shot('group');assert 'Leo IV' in p.inner_text('#rhs')
  ev("enter13('near',0)");shot('star');c('#open13');assert 'Proxima' in ev("$('detail').textContent")
  ev("openField(44)");shot('sensor');ev("detector13=413;sensor13()");c('#prior13');shot('prior')
  ev('openField(45)');shot('m74');c('#width13');c('#whNext');p.select_option('#layer13','2');shot('m74alt')
  ev("enter13('cosmos',128)");shot('cos');c('#open13');assert '388757' in p.inner_text('#rhs')
  ev('go(0);scale(0);jump13()');shot('end')
  p.close()
 b.close()
