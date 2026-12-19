from playwright.sync_api import sync_playwright
from pathlib import Path
def exercise(page):
 errors=[]
 page.set_default_timeout(3800);page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(Path('../Parallax.html').resolve().as_uri())
 def shot(n):
  page.wait_for_timeout(150);page.screenshot(path=n+'.jpg',quality=87)
 def click(s):page.locator(s).first.click()
 def go(i):page.locator('#top button').nth(i).click()
 def field(i):
  go(1)
  if page.locator('#studyPick').is_visible():page.select_option('#studyPick',str(i))
  else:page.locator('#tabbar button').nth(i).click()
 def scale(i):page.locator('#scales button').nth(i).click()
 click('text=Send light from Earth');page.wait_for_timeout(570);shot('shine')
 scale(1);click('text=Ross 248');shot('pass')
 print(page.inner_text('#detail')[:350])
 scale(4);click('text=175 rotation curves');shot('sparc')
 click('#jumpCurve');shot('rot')
 page.locator('#massLight').fill('80');page.locator('#ringIndex').fill('3')
 print(page.inner_text('#rhs')[:350])
 print('tested disks',page.evaluate("""()=>{let el=$('galaxy');for(let i=0;i<el.options.length;i++){el.selectedIndex=i;el.onchange();if(/NaN|undefined/.test($('rhs').innerText))throw Error(el.value)}return el.options.length}"""))
 page.select_option('#galaxy',value='NGC3109');click('text=Compare Local Group record');click('#jumpCurve')
 click('text=Locate in 3D');print(page.inner_text('#detail')[:230])
 field(6);shot('rootscreenshot');page.select_option('#team',index=2);print(page.inner_text('#rhs')[:460])
 field(7);click('#shift');shot('event');print(page.inner_text('#fitinfo'))
 page.select_option('#wave',index=1);click('#unshift');page.locator('#lag').fill('376')
 click('#rhs .plotbutton');print(page.inner_text('#detail')[:220])
 page.set_viewport_size({'width':390,'height':810})
 for i in [0,1,4,5]:
  scale(i);shot('mob'+str(i));print(i,page.evaluate('document.body.scrollWidth'),page.locator('#timebox').bounding_box())
 for i in [6,7,8]:
  field(i);shot('mob'+str(i));print(i,page.evaluate('document.body.scrollWidth'))
 print('errors',errors)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 exercise(b.new_page(viewport={'width':1340,'height':920}))
