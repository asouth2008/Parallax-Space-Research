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
   p.screenshot(path='/tmp/ck22'+str(w)+n+'.jpg',quality=83,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');c('#top button:nth-child(2)');shot('map');assert ev('lab===64')
  def drag(k):
   o=p.locator(k);o.scroll_into_view_if_needed()
   a=o.bounding_box();x=a['x']+55;y=a['y']+65
   before=o.evaluate('o=>o.toDataURL()')
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+79,y+80,steps=4);p.mouse.up();p.wait_for_timeout(130)
   assert o.evaluate('o=>o.toDataURL()')!=before
  assert ev('horizonCache18.a.length===10842')
  ev('openField(82)');shot('probe')
  def slide():
   p.locator('#slide22').focus();p.keyboard.press('End');p.keyboard.press('Home')
  def button(t):p.locator('#lhs,#rhs').get_by_role('button',name=t,exact=True).first.click()
  slide();button('Pioneer 10');button('Voyager 1');button('Future stellar passes ↗');shot('pass');drag('#path22');slide()
  button('Voyager 2');shot('passb');p.select_option('#choose22','5')
  ev('openField(84)');shot('new');button('Original');shot('raw');button('Ramp check');shot('alt');button('Ramp + survey');button('±0.3 pixel per axis');shot('shift');button('Examine Webb colors ↗');shot('webb');button('Check October repeats ↗');button('Brick 24');shot('repeat');button('F213 · late');button('Brick 38');shot('repeatb');button('Webb B 452');shot('edge')
  ev('openField(85)');shot('ring');button('F150W');button('Trace ridge');shot('ringb');button('Find in 3D ↗');shot('mapb')
  ev('openField(86)');shot('radio');slide();button('Find in 3D ↗');shot('mapc')
  ev('openField(86)');button('155 pulsars');shot('pulsar');button('Pulsar clocks ↗');shot('clocks')
  ev('openField(87)');shot('wave');slide();button('Zero shift');button('GW170817');shot('waveb')
  p.close()
 b.close()
