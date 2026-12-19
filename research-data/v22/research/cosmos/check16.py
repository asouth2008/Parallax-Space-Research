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
   p.screenshot(path='/tmp/ck16'+str(w)+n+'.jpg',quality=83,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])
  shot('home');c('#top button:nth-child(2)');shot('tour');assert ev('lab===60')
  c('#study16');shot('disk');c('#lhs button:text-is("F213")');c('#rhs button:text-is("Wide strip")');p.locator('#rad16').press('ArrowLeft');shot('roman');c('#lhs button:text-is("One sky ↗")');shot('sky');c('#open13');assert ev('lab===57')
  ev('selectPair16(5449)');c('#closest16');shot('pass');c('text=Magnify pass');shot('close');assert ev("passData16().f[flight16].b===919")
  c('#lhs button:text-is("Ross 867")');shot('ross')
  ev('openField(59)');shot('exp');p.select_option('#rank16','4');shot('four')
  ev('openField(60)');p.select_option('#route16','20');c('#study16');shot('deep');assert ev('lab===43')
  ev('openField(60)');p.select_option('#route16','5');c('#goto16');assert ev('page===0&&active===0&&chosen===5')
  p.close()
 b.close()
