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
   p.screenshot(path='/tmp/ck21'+str(w)+n+'.jpg',quality=83,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');c('#top button:nth-child(2)');shot('map');assert ev('lab===64')
  def drag(k):
   o=p.locator(k);o.scroll_into_view_if_needed()
   a=o.bounding_box();x=a['x']+55;y=a['y']+65
   before=o.evaluate('o=>o.toDataURL()')
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+79,y+80,steps=4);p.mouse.up();p.wait_for_timeout(130)
   assert o.evaluate('o=>o.toDataURL()')!=before
  assert ev('horizonCache18.a.length===10740')
  ev('openField(76)');shot('vis');drag('#vis21');c('#lhs button:text-is("Closest to Jupiter")');c('#lhs button:text-is("Jupiter")');shot('fly');c('#skyvis21');c('#visit18');assert ev('lab===76')
  c('#lhs button:text-is("Whole passage")');c('#lhs button:text-is("2I / Borisov")');p.locator('#vtime21').press('End');shot('bor')
  ev('openField(77)');shot('fit');c('#rhs button:text-is("One source")');assert '19.87' in p.inner_text('#rhs')
  ev('openField(78)');shot('brick');c('#rhs button:text-is("Brick 65")');p.select_option('#layers21','213');shot('blend');assert '0.141' in p.inner_text('#rhs')
  ev('openField(79)');shot('spin');drag('#spin21');c('#rhs button:text-is("Nearby clock")');c('#pulsemap21');c('#visit18');assert ev('lab===79')
  ev('openField(80)');shot('sat');assert '10.25' in p.inner_text('#rhs');p.locator('#distance21').fill('784');assert '13.16' in p.inner_text('#rhs');drag('#sats21');p.select_option('#satpick21','7');c('#lhs button:text-is("Full sample")');shot('swap')
  ev('openField(81)');shot('bao');c('#near21');shot('clock');assert ev('lab===75')
  p.close()
 b.close()
