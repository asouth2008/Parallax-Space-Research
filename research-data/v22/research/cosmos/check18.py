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
   p.screenshot(path='/tmp/ck18'+str(w)+n+'.jpg',quality=83,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');c('#top button:nth-child(2)');shot('map');assert ev('lab===64')
  def drag(k):
   o=p.locator(k);o.scroll_into_view_if_needed()
   a=o.bounding_box();x=a['x']+55;y=a['y']+65
   before=o.evaluate('o=>o.toDataURL()')
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+79,y+80,steps=4);p.mouse.up();p.wait_for_timeout(130)
   assert o.evaluate('o=>o.toDataURL()')!=before
  drag('#reach18');c('text=One hour');c('text=Isolate outer');shot('solar');c('#goals18 button:has-text("Ceres")');shot('ceres');c('#visit18');assert ev('points[chosen].spkid==20000001')
  ev('jump18("NGC 1317")');c('#visit18');shot('ring');drag('#rings18')
  c('#lhs button:text-is("Velocity")');c('text=15.7°');p.locator('#az18').press('Home');shot('velocity');c('#lhs button:text-is("Roman")');shot('wfi')
  ev('openField(66)');shot('pixels');c('text=Original stack');c('#lhs button:text-is("Kepler-67")');p.select_option('#q18','4');shot('quarter');c('#lhs button:text-is("Roman field ↗")');assert ev('lab===63')
  c('#lhs button:text-is("Transit pixels")');assert ev('lab===66')
  p.close()
 b.close()
