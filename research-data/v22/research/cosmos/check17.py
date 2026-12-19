from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--enable-precise-memory-info'])
 for w,h in [(1400,970),(380,810)]:
  p=b.new_page(viewport=dict(width=w,height=h));errors=[];p.on('pageerror',lambda e:errors.append(e.stack));p.set_default_timeout(4200)
  p.goto(Path('../Parallax.html').resolve().as_uri());ev=p.evaluate;c=p.click
  def shot(n):
   p.wait_for_timeout(150)
   print(n,w,ev('[lab,document.body.scrollWidth,Math.round(performance.memory.usedJSHeapSize/1e6),performance.getEntriesByType("navigation")[0].loadEventEnd]'),errors,flush=True)
   p.screenshot(path='/tmp/ck17'+str(w)+n+'.jpg',quality=83,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');c('#top button:nth-child(2)');shot('tour');assert ev('lab===60')
  c('#lhs button:text-is("Orion Bar")');shot('bar');c('text=Roman check');c('#lhs button:text-is("Roman")');c('text=Aligned');shot('roman')
  c('#lhs button:text-is("Cluster planets")');shot('star');c('text=F213');shot('red');c('#lhs button:text-is("Kepler-67")');shot('pair');p.locator('#epoch17').press('Home');p.locator('#day17').press('ArrowRight');c('text=+¼ orbit');shot('blank')
  c('#sky17');shot('sky');c('#open13');assert ev('lab===63')
  c('text=Cluster in 3D');shot('cluster');print(ev("points[chosen]?.name"))
  ev('openField(62)');shot('tide');c('text=Largest shift');c('text=120% halo');shot('strong');c('text=Rotate 3D tracks');shot('flight');c('text=Gravity test');assert ev('lab===62')
  p.close()
 b.close()
