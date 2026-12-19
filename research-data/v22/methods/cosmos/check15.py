from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--enable-precise-memory-info'])
 for w,h in [(1440,1000),(380,810)]:
  p=b.new_page(viewport=dict(width=w,height=h));errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(4500)
  p.goto(Path('../Parallax.html').resolve().as_uri());ev=p.evaluate;c=p.click
  def shot(n):
   p.wait_for_timeout(220)
   print(n,w,ev('[document.body.scrollWidth, Math.round(performance.memory.usedJSHeapSize/1e6), performance.getEntriesByType("navigation")[0].loadEventEnd]'),errors,flush=True)
   p.screenshot(path='/tmp/new15'+str(w)+n+'.jpg',quality=82,full_page=True)
   assert not errors and ev('document.body.scrollWidth<=innerWidth') and not any(k in p.inner_text('body') for k in ['NaN','undefined','Infinity'])


  shot('home')
  for i in [51,52,53,54,55,56]:
   ev(f'openField({i})');shot(str(i))
   if i==51:
    p.select_option('#dd15','0');p.select_option('#range15','12');shot('all');c('#skyV15');c('#open13');assert ev('lab===51')
   if i==52:p.select_option('#ap15','30');c('text=Hubble F814W');shot('red')
   if i==53:p.select_option('#redPick15','21968');shot('redstar');assert 'NGC_300-46' in p.inner_text('#rhs')
   if i==54:c('#romanGo15');assert ev("lab===53&&colorIndex15===479");ev('openField(54)');c('#lhs button:text-is("Next")');shot('next')
   if i==55:
    c('#back15');p.select_option('#dest15','19');shot('far');c('#jump15');assert '114356' in p.inner_text('#detail')
   if i==56:p.select_option('#radial15','4');c('text=Nov 22, 2019');shot('outer')
  p.close()
 b.close()
