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
   p.screenshot(path='/tmp/ck20'+str(w)+n+'.jpg',quality=83,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');c('#top button:nth-child(2)');shot('map');assert ev('lab===64')
  def drag(k):
   o=p.locator(k);o.scroll_into_view_if_needed()
   a=o.bounding_box();x=a['x']+55;y=a['y']+65
   before=o.evaluate('o=>o.toDataURL()')
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+79,y+80,steps=4);p.mouse.up();p.wait_for_timeout(130)
   assert o.evaluate('o=>o.toDataURL()')!=before
  assert ev('horizonCache18.a.length===10580')
  c('text=Follow B 452');shot('repeat')
  assert all(v in p.inner_text('#rhs') for v in ['+23.9%', '+18.6%', '+18.2%', '+16.1%', '+13.7%', '+10.2%', '+11.7%']),p.inner_text('#rhs')
  c('#rhs button:text-is("B 184")');c('#lhs button:text-is("4×")');p.select_option('#which20','0');shot('detail');c('#prior20');assert ev("pick19===184")
  ev('openField(72)');shot('cluster');c('#lhs button:text-is("Quintuplet")');p.select_option('#epoch20','9');shot('roman');c('#map20');c('#visit18');assert ev("lab===72&&area20==='pistol'")
  ev('openField(73)');shot('pair');drag('#pair20');c('#lhs button:text-is("Halo frame")');c('#lhs button:text-is("784 kpc")');p.locator('#mass20').press('End');p.locator('#era20').press('End');shot('halo')
  ev('openField(74)');shot('io');drag('#io20');c('#short20');shot('short');c('#today20');assert '2026-12-12' in p.inner_text('#stamp20')
  ev('openField(75)');shot('clock');c('#lhs button:text-is("3D survey")');drag('#cosclock20');shot('survey');c('#lhs button:has-text("All scales")');assert ev("target18==='DES 1339609'");c('#visit18');assert ev('lab===75')
  p.close()
 b.close()
