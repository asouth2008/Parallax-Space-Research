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
   p.screenshot(path='/tmp/new14'+str(w)+n+'.jpg',quality=82,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])

  ev('openField(46)');shot('sn');c('text=F213');p.select_option('#ann14','9');p.select_option('#cen14','tns');p.select_option('#dist14','9.1');c('#snSky14');shot('sky');c('#open13');assert ev('lab==46')
  ev('openField(47)');shot('m74');c('text=NGC 1433');shot('host');p.select_option('#gasField14','LOGU');c('#next14');c('text=Zoom 3×');shot('zoom')
  ev('openField(48)');shot('corr');p.select_option('#obs14','inf2100w');p.select_option('#peak14','3');c('text=Webb peak');assert ev('whPeak===3');c('text=Nearest gas');assert ev('id14===477')
  ev('openField(50)');shot('split');c('text=Nov 22 · Hα');c('text=3D velocities');shot('cube');c('#regionSky14');c('#open13');assert ev('id14===462&&lab===47')
  ev('openField(49)');shot('world');p.select_option('#place14','0');ev('setTime14(120)');shot('den');c('#geo14');assert ev('centerTime13===120');p.close()
 b.close()
