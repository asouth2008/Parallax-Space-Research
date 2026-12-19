from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--enable-precise-memory-info'])
 for w,h in [(1440,1100),(380,810)]:
  p=b.new_page(viewport=dict(width=w,height=h));errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(3700)
  p.goto(Path('../Parallax.html').resolve().as_uri());ev=p.evaluate;c=p.click
  def shot(n):
   p.wait_for_timeout(190)
   print(n,w,ev('[document.body.scrollWidth, Math.round(performance.memory.usedJSHeapSize/1e6), performance.getEntriesByType("navigation")[0].loadEventEnd]'),errors,flush=True)
   p.screenshot(path='/tmp/eleven'+str(w)+n+'.jpg',quality=82,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home')
  ev('openField(36)');shot('slit');p.select_option('#wd11','30');p.select_option('#nod11','2');p.select_option('#ap11','3');p.select_option('#lineObj','0');shot('alt')
  c('#fullLine');assert '20086025' in p.inner_text('#rhs');c('#rhs button:has-text("2D spectra")');c('#skyLine');assert '20086025' in ev("$('detail').textContent")
  ev('openField(37)');shot('field')
  c('#mate11');shot('mate')
  p.select_option('#cos11','0');c('#aperture11');ev('angle11=1.57;cosLab11()');shot('far')
  c('#other11');assert ev('lab===31')
  ev('openField(37)');p.select_option('#cos11','469');shot('end')
  ev('openField(38)');shot('ruler');ev("$('z11').value=1600;$('z11').oninput({target:$('z11')})")
  for i in range(6):
   ev(f"go(0);scale({i})");assert 'Angular ruler' in ev("$('detail').textContent")
  ev("openPlanets('HR 8799')");c('#hostRuler11');shot('planet');assert 'HR 8799' in p.inner_text('#rhs')
  ev('openField(37);skyPick=0;cosLab11();loc11(cos11()[0].name)');assert '452485' in ev("$('detail').textContent")
  p.close()
 b.close()
