from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':820})
 p.goto(Path('../Parallax.html').resolve().as_uri())
 err=[];p.on('pageerror',lambda e:err.append(str(e)))
 print('payload count',p.evaluate("""()=>{let ks=[...document.querySelectorAll("script[id^=payload-]")];for(let k of ks){let u=load(k.id.slice(8)); if(u===null)throw Error(k.id)}return ks.length}"""),flush=True)
 for i in [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87]:
  p.evaluate(f'openField({i})');p.wait_for_timeout(120)
  print(i,p.evaluate('[lab,document.body.scrollWidth,innerWidth]'),err,flush=True)
  assert not err and p.evaluate("document.body.scrollWidth<=innerWidth")
 print('ok')
 b.close()
