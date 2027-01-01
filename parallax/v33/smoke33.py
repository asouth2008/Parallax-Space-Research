"""Local no-network viewer smoke tests. Run with HTML, then original Sky-data.zip."""
import os,sys,time
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('PARALLAX_CHROME'),headless=True,
                               args=['--disable-dev-shm-usage'])
    for w,h in [(1366,900),(390,844)]:
        page=browser.new_page(viewport=dict(width=w,height=h),is_mobile=w<500,has_touch=w<500)
        errors=[]
        page.on('pageerror',lambda x:errors.append(str(x)))
        page.on('request',lambda r:errors.append(r.url[:100]) if r.url.startswith('http') else None)
        page.context.set_offline(True)
        t=time.perf_counter()
        page.goto(Path(sys.argv[1]).resolve().as_uri(),timeout=60000)
        print(w,'load s',round(time.perf_counter()-t,3),flush=True)
        assert page.evaluate('plates27===undefined && evidence27===undefined && plates26===undefined && evidence26===undefined && plates25===undefined && evidence25===undefined && evidence23===undefined && evidence24===undefined && plates24===undefined')
        page.set_default_timeout(6000)
        assert page.locator('#title').inner_text()=='Four paths, one quasar',errors

        def route(i):
            page.locator('#routes28 button').nth(i).click()
            assert page.evaluate('scene28')==i and not errors,errors
        def option(label):
            if not page.locator('#right').is_visible():page.locator('#toggle').click()
            page.locator('#detail').get_by_role('button',name=label,exact=True).first.click()
            assert not errors,errors
        def hide():
            if w<500 and page.locator('#right').is_visible():page.locator('#hide').click()
        def snap(name):
            if os.getenv('PARALLAX_CAPTURE'):page.screenshot(path=f'{name}{w}.jpg',quality=88)
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
        def tab32(k):
            page.locator('#timebox button').nth(k).click()
            assert not errors,errors
        page.wait_for_function("bit28.photo33rays?.naturalWidth")
        snap("lens33");print("first lens s",round(time.perf_counter()-t,3),flush=True)
        option('1.75');t1=page.evaluate('path33().delay');option('2.25')
        assert page.evaluate('path33().delay')>t1+100
        option('Webb 356');option('C − A');assert page.evaluate('path33().delay')<0
        option('D − A');option('Rays');hide();snap('rays33')
        option('M31 halo');option('784 kpc');option('1.3×');hide();snap('halo33')
        assert page.evaluate('path33().s.impact>172')
        option('761 kpc');option('1×');option('2.00');option('Gaia + HST');option('Composite');hide()
        route(0);page.wait_for_function('hit28.length===17')
        assert page.evaluate("stars28[14].pc>2e9 && stars28[15].pc>5e9")
        option('Dragon arc');hide();page.wait_for_function('bit28.photo33cluster?.naturalWidth')
        snap('cluster33');option('Dec 24');option('Dec 29');option('Peak 3');option('Arc');hide()
        page.wait_for_function('bit28.photo33wing?.naturalWidth');snap('wing33')
        tab32(2);option('8″');option('850 kpc');hide()
        page.wait_for_function('bit28.photo33shocks?.naturalWidth');snap('rim33')
        option('809 kpc');option('Both SNRs');option('M51 check');option('North');option('Tight mask');hide()
        page.wait_for_function('bit28.photo31ntri?.naturalWidth')
        tab32(3);hide();snap('series33');option('Aperture');option('High');hide()
        page.wait_for_function('bit28.photo33tile150?.naturalWidth')
        option('Polar field');hide();page.wait_for_function('bit28.photo33pole?.naturalWidth')
        option('v32 correction');hide();page.wait_for_function('bit28.photo33swap?.naturalWidth');snap('corrected33')
        tab32(4)
        print('v33 workflows pass',flush=True)
        page.wait_for_function("bit28.photo32wave22?.naturalWidth && bit28.photo32wave23?.naturalWidth")
        print('elapsed through legacy images s',round(time.perf_counter()-t,3),flush=True)
        snap('arrival')
        option('Blink');hide();page.wait_for_function('flip32===1')
        option('Luna');option('Vectors');hide();snap('luna')
        option('October');option('Sheet');option('3.1 kpc')
        before=page.evaluate('delay32().z');option('3.7 kpc')
        assert page.evaluate('delay32().z')!=before
        hide();snap('slab');option('3.4 kpc');hide()
        tab32(1);option('C');option('Medium');hide()
        page.wait_for_function("bit28.photo32medium?.naturalWidth>0");snap('knots')
        option('Depth');option('67.4');hide();snap('ladder')
        option('Ring');option('D foreground');option('300 km/s');hide();snap('sis')
        route(0);page.wait_for_function('hit28.length===17');snap('atlas')
        assert page.evaluate("stars28[12].name==='UDS C' && stars28[12].pc>4.25e9")
        option('M51 → spin');option('17°');mass=page.evaluate('disk32().mass')
        option('27°');assert page.evaluate('disk32().mass')<mass*.6
        option('Observed');hide();snap('co')
        option('Spectrum');hide();snap('line')
        tab32(3);option('21 µm');hide();page.wait_for_function("bit28.photo32rim2100w?.naturalWidth");snap('rim32')
        option('Roman check');hide();page.wait_for_function("bit28.photo32south?.naturalWidth");snap('wfi')
        tab32(4)
        page.wait_for_function('bit28.photo31dust50?.naturalWidth>0');snap('echo')
        def newview(k):
            page.locator('#timebox button').nth(k).click()
            assert not errors,errors
        option('Change');hide();page.wait_for_function('bit28.photo31change?.naturalWidth>0');snap('diff')
        option('3D');option('1950');assert page.evaluate('sheet31().z>0')
        option('1680');assert page.evaluate('sheet31().z<0')
        option('3.7 kpc');hide();snap('depth31');route(0);page.wait_for_function('hit28.length===17')
        assert page.evaluate('stars28[10].pc===3700 && stars28[11].pc>3700')
        option('Cas A → echo');hide();option('3.4 kpc');option('Dec 15');option('Light');hide()
        newview(1);option('North');option('Support');hide();snap('support')
        option('CO');hide();page.wait_for_function('bit28.photo31ngas?.naturalWidth>0')
        option('Composite');hide();snap('hydrogen')
        newview(2);option('F087');hide();page.wait_for_function("bit28['photo31a12-22087']?.naturalWidth>0");snap('returns')
        option('Clock');option('205 min');hide();snap('testclock')
        newview(3);hide();page.wait_for_function('bit28.photo31uds?.naturalWidth>0');snap('deep');option('Arc');hide();page.wait_for_function('bit28.photo31arc?.naturalWidth>0');snap('arc31')
        option('Overlay');hide();page.wait_for_function('bit28.photo31primer?.naturalWidth>0');snap('uds31')
        newview(4)
        page.wait_for_function('bit28.photo30gas?.naturalWidth>0');snap('entry')
        def branch(k):
            page.locator('#timebox button').nth(k).click()
            assert page.evaluate('view29')==k and not errors,errors
        option('1');assert '0.522' in page.locator('#detail').inner_text();option('All')
        option('Webb');option('No CO');option('100 pc');option('7.59 Mpc');option('Both')
        assert '107' in page.locator('#detail').inner_text()
        hide();snap('prediction')
        option('Split');option('CO');option('1.5″');hide();snap('split')
        branch(7);page.wait_for_function('bit28.photo30blue?.naturalWidth>0');snap('quad')
        option('Hubble');hide();page.wait_for_function('bit28.photo30lens?.naturalWidth>0')
        option('Clocks');option('Planck18');option('0.8×')
        assert '5.37' in page.locator('#detail').inner_text()
        hide();snap('delay')
        option('Motion');option('4.7');hide();snap('motion')
        branch(6);option('Other fields →');option('Visit B');hide();page.wait_for_function('bit28.photo30rim04?.naturalWidth>0')
        snap('second')
        option('4.44 µm');hide();page.wait_for_function('bit28.photo30ribbons?.naturalWidth>0')
        option('Roman');hide();page.wait_for_function('bit28.photo30south?.naturalWidth>0')
        route(0);page.wait_for_function("hit28.length===17")
        assert page.evaluate('Math.abs(stars28[6].pc-7590000)<1 && stars28[9].pc>1056e6')
        p=page.evaluate('hit28.find(q=>q[3]===8)');page.locator('#sky').click(position=dict(x=p[0]+4,y=p[1]))
        assert page.evaluate('view29===7 && cos30===1')
        branch(0)
        page.wait_for_function('places.some(p=>p[2]>=200000)')
        p=page.evaluate('places[places.length-20]')
        page.locator('#sky').click(position=dict(x=p[0],y=p[1]))
        assert page.evaluate('pick29>=0')
        option('Reverse');option('NE recedes');hide()
        branch(1);snap('spin')
        q=page.evaluate('pole29().h.peri')
        option('SE near');assert page.evaluate('pole29().h.peri')==q and 'Clockwise' in page.locator('#read28').inner_text()
        option('NW near');hide()
        branch(2);r=page.evaluate('pole29().sat.a')
        option('Cored');assert page.evaluate('pole29().sat.a')>2*r
        page.locator('#sat29').select_option('ngc_0205')
        option('1.3×');hide();snap('gravity')
        branch(4);page.wait_for_function('bit28.photo29mW?.naturalWidth>0');snap('images')
        if not page.locator('#right').is_visible():page.locator('#toggle').click()
        page.locator('input[aria-label="Reveal bands"]').focus();page.keyboard.press('End')
        assert page.evaluate('wipe29')==100
        option('Roman');option('Webb');option('NGC 604')
        page.wait_for_function('bit28.photo29nI?.naturalWidth>0');snap('rim')
        option('Quasar');hide();page.wait_for_function('bit28.photo29qW?.naturalWidth>0')
        branch(5);snap('phase');option('UTC');option('Double period');hide()
        route(0);page.wait_for_function("hit28.length===17")
        p=page.evaluate('hit28.find(q=>q[3]===6)')
        page.locator('#sky').click(position=dict(x=p[0]+4,y=p[1]))
        assert page.evaluate('scene28===3 && view29===6')
        route(0);page.wait_for_function("hit28.length===17")
        snap('map')
        p=page.evaluate("hit28.find(q=>q[3]===2)")
        page.locator('#sky').click(position=dict(x=p[0]+4,y=p[1]))
        assert page.evaluate('scene28===1')
        page.wait_for_function('bit28.LS?.naturalWidth>0')
        option('La Palma');option('Ingress')
        assert '04:31:12' in page.locator('#stamp28').text_content()
        option('Sphere');option('Ingress')
        assert '04:31:12' not in page.locator('#stamp28').text_content()
        option('z 1.862 ⚠');option('PS1 gri')
        assert '10.276' in page.locator('#detail').text_content()
        hide();page.wait_for_function('bit28.PS?.naturalWidth>0')
        snap('crossing')
        route(2);option('GO 7782')
        assert '2.599' in page.locator('#read28').text_content()
        option('Shared drift');assert '2.718' in page.locator('#read28').text_content()
        option('Vectors');option('Minimum¹');option('500');option('Rotate in 3D')
        assert '510 AU' in page.locator('#read28').text_content()
        hide();page.locator('#sky').focus();page.keyboard.press('ArrowLeft')
        snap('depth');option('Compare');hide()
        page.wait_for_function('bit28.o1581?.naturalWidth>0')
        snap('match')
        route(3);branch(3);option('Supergiants');option('Jump to first minimum')
        assert '3 kpc' in page.locator('#read28').text_content()
        option('Halo');option('784 kpc');option('3');hide()
        snap('orbits')
        route(0)
        page.locator('#epoch28').focus();page.keyboard.press('Home')
        page.wait_for_function('hit28.length===0')
        page.keyboard.press('End');page.wait_for_function('hit28.length===17')
        page.locator('#play').click();page.wait_for_function('t28[0]<17');page.locator('#play').click()
        page.locator('#epoch28').focus();page.keyboard.press('End')
        page.locator('#scales button').first.click()
        assert page.evaluate('active===0')
        page.locator('#paths28').click()
        route(4);option('7.7 µm');hide()
        page.wait_for_function("bit28['m7.7']?.naturalWidth>0")
        page.locator('#epoch28').focus();page.keyboard.press('End')
        assert '56.586' in page.locator('#read28').text_content()
        option('v27 infrared slope ↗')
        page.locator('#trace28').click()
        assert page.evaluate('scene28===4 && active===6 && !page')
        print('Path checks',w,'OK',errors,flush=True)
        page.locator('#top button').nth(1).click()
        page.locator('#studyPick').select_option('114')
        page.set_default_timeout(4500)
        assert 'Dust at different distances' in page.locator('#lhs').inner_text(),errors
        def choose(i):
            page.locator('#studyPick').select_option(str(i))
        def press(side,label):
            page.locator('#'+side).get_by_role('button',name=label,exact=True).first.click()
        for i in range(114,120):
            choose(i)
            print('v27',i,flush=True)
            assert not errors,errors
            if i==114:
                old=page.locator('#read27').inner_text()
                page.locator('#map27 circle').nth(110).click()
                assert page.locator('#read27').inner_text()!=old
                page.locator('#xp27').select_option('6')
                assert page.locator('#read27').inner_text() and page.locator('#xp27').input_value()=='6'
                press('lhs','West')
                press('lhs','Optical matches')
                press('rhs','Omit young')
                assert '0.328' in page.locator('#rhs').inner_text()
                press('rhs','Audit the matches')
                assert page.locator('#studyPick').input_value()=='115'
                choose(114)
            elif i==115:
                press('lhs','19–20')
                assert '7241' in page.locator('#lhs').inner_text()
            elif i==116:
                press('lhs','30')
                press('lhs','6σ')
                press('lhs','Red +0.6')
                assert '228' in page.locator('#rhs').inner_text()
            elif i==117:
                press('lhs','Native')
                press('rhs','1.6″')
                press('lhs','15 µm')
                page.wait_for_function("Array.from(document.querySelectorAll('.pair26 img')).every(el=>el.naturalWidth>0)")
                assert page.locator('.pair26').evaluate("""root => Array.from(root.querySelectorAll('.vframe26')).every(f => {
                    let i=f.querySelector('img').getBoundingClientRect(),s=f.querySelector('svg').getBoundingClientRect();
                    return Math.abs(i.x+i.width/2-s.x-s.width/2)<.2 && Math.abs(i.y+i.height/2-s.y-s.height/2)<.2
                })""")
                assert '139.38' in page.locator('#rhs').inner_text()
            elif i==118:
                press('lhs','S103')
                press('lhs','Timing residuals')
                assert '-97.91' in page.locator('#rhs').inner_text()
            else:
                press('lhs','Sky 3')
                press('lhs','Carbon redshift')
                press('lhs','±0.008 µm')
                press('rhs','0.52″')
                assert '13.366175' in page.locator('#rhs').inner_text()
            page.locator('#rhs summary').first.click()
            assert page.locator('#rhs details a').count()>=7
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,i)
            assert not errors,(w,i,errors)
            if i in (117,119):
                page.locator('#rhs button',has_text='Locate ').first.click()
                assert page.locator('#target18').inner_text()==page.evaluate("data27().sky.find(a=>a.idx==="+str(i)+").name")
                page.locator('#visit18').click()
                assert page.locator('#studyPick').input_value()==str(i)
        for i in range(108,114):
            choose(i)
            print('v26',i,flush=True)
            if i in (108,110):
                page.wait_for_function("document.querySelector('.vframe26 img').naturalWidth>0")
                if i==108:
                    before=page.locator('#star26').inner_text()
                    page.locator('.vframe26').first.click(position=dict(x=55,y=90))
                    assert page.locator('#star26').inner_text()!=before
                    press('lhs','Western field')
                    press('lhs','Side by side')
                else:press('lhs','Webb F277W')
                assert page.locator('.pair26 img').count()==2
                press('lhs','Slide divider')
                page.locator('#mix26').focus()
                page.keyboard.press('ArrowRight')
                assert '51%' in page.locator('#layer26').get_attribute('style')
            if i==109:
                press('lhs','Dust map')
                press('lhs','Isolated')
                page.locator('#fld26').select_option('6')
                assert 'wfi05' in page.locator('#spot26').inner_text()
            if i==111:
                press('lhs','Annulus')
                press('lhs','All')
                assert '260' in page.locator('#lhs').inner_text()
            if i==112:
                press('lhs','Sky nod')
                press('lhs','CO')
                press('rhs','0.40″')
                assert '0.400″' in page.locator('#lhs svg').last.text_content()
                assert '0.155' in page.locator('#rhs').inner_text()
            if i==113:
                press('lhs','Sky A')
                press('lhs','Stellar redshift')
                press('rhs','0.425″')
                assert '8.62' in page.locator('#lhs').inner_text()
            page.locator('#rhs summary').first.click()
            assert page.locator('#rhs details a').count()>=5
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,i)
            assert not errors,errors
            if i==112:
                press('rhs','Open track at emission')
                assert page.locator('#studyPick').input_value()=='76'
                assert abs(float(page.locator('#vtime21').input_value())-2461350.19)<.02
            if i==113:
                press('rhs','Locate Pablo’s Galaxy')
                assert page.locator('#target18').inner_text()=='Pablo’s Galaxy'
                page.locator('#visit18').click()
                assert page.locator('#studyPick').input_value()=='113'
        page.locator('#top button').nth(3).click()
        assert 'Aaron South' in page.locator('#credits').text_content()
        page.locator('#top button').nth(1).click()
        for i in range(102,108):
            choose(i)
            print('v25',i,flush=True)
            if i in (102,103):
                if i==102:page.locator('#lhs button',has_text='F106').click()
                page.locator('#lhs button',has_text='Δ late').click()
                page.locator('#rhs button',has_text='0.30').click()
                page.locator('#play25').click()
                page.wait_for_function("document.querySelector('#top25').style.opacity==='0' && document.querySelector('#top25').naturalWidth>0")
                page.locator('#play25').click()
                page.locator('#mix25').focus()
                page.keyboard.press('ArrowLeft')
                assert page.locator('#top25').evaluate("el=>el.style.opacity")=='0.99'
            if i==104:
                page.locator('#scan25').focus();page.keyboard.press('End')
                assert page.locator('#reading25').inner_text()
                page.locator('#lhs button',has_text='08 · F184').click()
                assert '3.36%' in page.locator('#rhs').inner_text()
            if i==105:
                page.locator('#rhs button',has_text='20″').click()
                page.locator('#rhs button',has_text='Color <').click()
                page.locator('#lhs button',has_text='F277W').click()
                page.wait_for_function("document.querySelector('#lhs img').naturalWidth>0")
            if i==106:
                page.locator('#lhs button',has_text='19346').click()
                page.locator('#lhs button',has_text='Hα').click()
                assert 'outside' in page.locator('#lhs').inner_text()
                page.locator('#lhs button',has_text='533583').click()
                assert '5.071' in page.locator('#lhs').inner_text()
            if i==107:page.locator('#lhs button',has_text='G395M').click()
            page.locator('#rhs summary').first.click()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,i,errors)
            if i in (105,106):
                page.locator('#rhs button',has_text='Locate ').first.click()
                assert page.locator('#target18').inner_text()==('Pegasus W' if i==105 else 'Skyfire 533583')
                page.locator('#visit18').click()
                assert page.locator('#studyPick').input_value()==str(i)
                if i==106:assert '5.071' in page.locator('#lhs').inner_text()
            assert not errors,(w,i,errors)
        choose(95)
        for i in (95,94,96,97,98,99,100,101):
            page.locator('#studyPick').select_option(value=str(i))
            print('new topic',i,flush=True)
            if i in (94,95,96,98,99,100):
                page.locator('#rhs button[onclick^="radii24"]').last.click()
                if i!=100:
                    page.locator('#lhs button[onclick^="selections24"]').nth(1).click()
                    page.locator('#mix24').focus()
                    page.keyboard.press('ArrowRight')
                    assert page.evaluate("document.getElementById('back24').style.opacity==='0.01'")
                page.wait_for_function("document.querySelector('#lhs img').naturalWidth>0")
            if i==97:
                page.locator('#lhs button[onclick^="selections24"]').last.click()
                assert '1.86%' in page.locator('#lhs').inner_text()
            page.locator('#rhs summary').first.click()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,i,errors)
            if i in (94,95,96,98,99):
                page.locator('#rhs button',has_text='Locate ').first.click()
                assert page.locator('#target18').inner_text()==page.evaluate("data24().sky.find(a=>a.idx==="+str(i)+").name")
                page.locator('#visit18').click()
                assert page.locator('#studyPick').input_value()==str(i)
            assert not errors,(w,i,errors)
        for i in (88,89,90,91,92,93,64,84,85,87,61,76,88):
            print('visiting',i,flush=True)
            page.locator('#studyPick').select_option(value=str(i))
            assert page.locator('#lhs').inner_text().strip(),(i,errors)
            if i>=88:
                page.locator('#lhs button[onclick^="state23"]').first.click()
                if i<91:page.locator('#rhs button[onclick^="state23"]').last.click()
                if i>=92:
                    page.locator('#time23').focus()
                    page.keyboard.press('ArrowRight')
                    assert page.locator('#read23').inner_text()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,i)
            assert not errors,(i,errors)
        page.locator('button',has_text='Locate MZS-1').click()
        assert page.locator('#target18').inner_text()=='MZS-1'
        page.locator('#visit18').click()
        assert page.locator('#studyPick').input_value()=='88'
        page.locator('#top button').nth(2).click()
        page.locator('#file').set_input_files(sys.argv[2])
        page.wait_for_function('chunk!==null')
        page.evaluate("() => {let r=obs.at(-1);$('region').value=r.field;bands();$('band').value=r.band;exposures();$('exposure').value=413;readCat()}")
        page.wait_for_function('chunk!==null && sel===413')
        print(w,'last catalog',page.locator('#bundle').inner_text(),errors,flush=True)
        assert not errors
        page.close()
    browser.close()
