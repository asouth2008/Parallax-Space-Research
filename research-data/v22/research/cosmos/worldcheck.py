from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1300,'height':850});errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 page.set_default_timeout(3500)
 page.goto(Path('../Parallax.html').resolve().as_uri())
 def check(n):
  page.wait_for_timeout(100);page.screenshot(path=n+'.jpg',quality=85)
  print(n,page.evaluate('[document.body.scrollWidth,innerWidth]'),errs,flush=True)
  assert not errs and page.evaluate('document.body.scrollWidth<=innerWidth')
  assert 'NaN' not in page.inner_text('body')
 page.click('text=Exoplanets');check('world1')
 page.click('#runWorld');page.wait_for_timeout(400);page.click('#runWorld');assert page.input_value('#planetTime')!='0'
 page.fill('#lookup','HR 8799');page.press('#lookup','Enter');assert 'HR 8799' in page.inner_text('#rhs')
 page.click('text=Locate in Milky Way');check('hostmap')
 page.click('#exploreWorlds');page.click('text=HR 8799 images');check('orbit1')
 for i in [1,2,3,0]:page.evaluate('hrChoice='+str(i)+'; imagingLab()')
 page.evaluate('study(11)');check('phase1');page.select_option('#whichStar','11969');page.select_option('#testStage','all');page.select_option('#multiple',index=1)
 page.click('text=Open original visits');assert page.input_value('#variable')=='L11969'
 page.evaluate('go(0);scale(1)');page.click('#exploreWorlds');assert 'Proxima' in page.inner_text('#rhs')
 page.set_viewport_size({'width':390,'height':780})
 for i in [9,10,11]:
  page.evaluate('study('+str(i)+')');check('worldm'+str(i))
 page.evaluate('go(0);scale(2,true)');check('hostm')
 page.evaluate('go(2)')
 page.set_input_files('#file','../Sky-data.zip',timeout=20000)
 page.select_option('#exposure','362');page.wait_for_function("chunk && chunk.n===obs[362].n",timeout=5000)
 print('Last catalog',page.inner_text('#bundle'),errs)
 assert not errs
