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
   p.screenshot(path='/tmp/ck19'+str(w)+n+'.jpg',quality=83,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');c('#top button:nth-child(2)');shot('map');assert ev('lab===64')
  def drag(k):
   o=p.locator(k);o.scroll_into_view_if_needed()
   a=o.bounding_box();x=a['x']+55;y=a['y']+65
   before=o.evaluate('o=>o.toDataURL()')
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+79,y+80,steps=4);p.mouse.up();p.wait_for_timeout(130)
   assert o.evaluate('o=>o.toDataURL()')!=before
  c('#visit18');shot('field');assert ev('lab===67');c('#rhs button:text-is("B 688")');c('#lhs button:text-is("4× detail")');p.select_option('#layer19','b213');shot('zoom')
  ev('openField(69)');shot('gc');p.select_option('#epoch19','9');shot('roman')
  ev('openField(68)');shot('orbit');drag('#grav19');c('#lhs button:text-is("Show system")');c('#apo19');shot('system');p.select_option('#body19','12');shot('exo');c('#jump19');shot('world')
  ev('openField(70)');shot('lines');target=ev("document.getElementById('line19').selectedOptions[0].textContent.split(' · ')[1]")
  c('#deep19');shot('deep');assert ev('points[chosen].name')==target,(ev('points[chosen].name'),target)
  ev('openField(70)');c('#lhs button:text-is("F212N")');c('#near19');shot('blue');assert ev("band19==='b212'")
  ev("jump18('Sgr A* field')");c('#visit18');assert ev('lab===69')
  p.close()
 b.close()
