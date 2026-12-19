from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':790});page.on('pageerror',lambda e:print('ERROR',e))
 page.goto(Path('../Parallax.html').resolve().as_uri());page.wait_for_timeout(350)
 def shot(n):page.screenshot(path=n+'.jpg',quality=86)
 shot('screen')
 for i in range(1,6):
  page.locator('#scales button').nth(i).click();page.wait_for_timeout(130);shot('s'+str(i))
 page.set_viewport_size({'width':390,'height':780});page.locator('#scales button').nth(0).click();shot('narrow')
 if len(sys.argv)>1:exec(open('checks.py').read())
