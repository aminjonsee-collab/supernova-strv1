'''Navigatsiya talab qilmaydigan Chromium DOM sinovi. Oflayn, haqiqiy marshrut va localStorage sinovi emas.'''
from pathlib import Path
import json,os,sys
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[3];checks=[];errors=[]
def passed(s):checks.append(s);print('PASS',s,flush=True)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});page.on('pageerror',lambda e:errors.append(str(e)));page.set_default_timeout(3000)
        page.set_content('<html lang="uz"><body><div class="shell"><aside id="sidebar"></aside><main id="main"></main></div></body></html>')
        for css in ['visualizers.css','lessons.css','highlight.css','bank.css']:page.add_style_tag(content=(ROOT/'assets/css'/css).read_text())
        for js in ['content.js','lessons.js','bank.js']:page.add_script_tag(content=(ROOT/'assets/js'/js).read_text())
        page.evaluate('''()=>{window.testState={version:1,theme:'light',sessions:{},lessons:{},problems:{}};window.saves=0;window.show=(path,q='')=>SatrBank.render(path,new URLSearchParams(q),document.querySelector('main'),document.querySelector('aside'),testState,()=>saves++,()=>{});}''')
        page.evaluate("show('/masalalar')");expect(page.locator('.bank-row')).to_have_count(30);page.get_by_role('button',name='Keyingi →').click();expect(page.locator('.bank-row')).to_have_count(30);passed('30 masalali pagination')
        page.get_by_label('Manba',exact=True).select_option('cses');page.get_by_label('Qidirish',exact=True).fill('1753');expect(page.locator('.bank-row')).to_have_count(1);passed('manba va matn filtrlari')
        page.evaluate("show('/masala/cses-1753')");expect(page.get_by_role('heading',name='String Matching')).to_be_visible();page.get_by_text('Yashirin yechim tahlili').click();expect(page.locator('details[open]')).to_have_count(1);passed('masala tafsiloti, yashirin yechim')
        page.get_by_label('Holat: String Matching').select_option('blocked');page.get_by_label('Shaxsiy izoh').fill('KMP <x>');page.get_by_label('Takrorlash sanasi').fill('2020-01-01');page.evaluate("show('/masala/cses-1753')");expect(page.get_by_label('Shaxsiy izoh')).to_have_value('KMP <x>');expect(page.get_by_label('Takrorlash sanasi')).to_have_value('2020-01-01');passed('status, sana va izoh DOM qayta render')
        page.evaluate("show('/doska')");page.get_by_label('Qidirish',exact=True).fill('cses-1753');expect(page.locator('.bank-column')).to_have_count(8);card=page.locator('[data-key="problem:cses-1753"]');expect(card).to_have_count(1);card.locator('.bank-drag-handle').drag_to(page.locator('[data-status="in_progress"] h2'));expect(page.locator('[data-status="in_progress"] [data-key="problem:cses-1753"]')).to_have_count(1);passed('Chromium real pointer drag-and-drop (filtrlangan doska)')
        page.set_viewport_size({'width':390,'height':844});page.get_by_label('Holat: String Matching').select_option('revisit');expect(page.locator('[data-status="revisit"] [data-key="problem:cses-1753"]')).to_have_count(1);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');passed('390px mobil select va overflow')
        page.evaluate("document.documentElement.dataset.theme='dark'");page.screenshot(path=str(ROOT/'manba/testlar/bank/mobile-dark.png'));passed('390px dark DOM skrinshot')
        page.evaluate("show('/')");expect(page.get_by_role('heading',name='Bugungi va kechikkan takrorlashlar (1)')).to_be_visible();passed('bosh sahifa, takrorlash')
        page.evaluate("show('/statistika')");expect(page.get_by_role('heading',name='O‘quv statistikasi')).to_be_visible();assert page.locator('progress').count()>=20;passed('statistika grafiklari')
        page.evaluate("show('/masala/cses-1753')");page.get_by_text('Holatlar tarixi').click();expect(page.locator('.bank-editor ol li')).to_have_count(3);passed('holatlar tarixi')
        for l in page.evaluate('SatrContent.lessons.map(l=>({id:l.id,n:l.problemIds.length}))'):
            page.evaluate('id=>SatrLessons.render("/dars/"+id,document.querySelector("main"),document.querySelector("aside"),testState,()=>{},()=>{})',l['id']);expect(page.locator('.bank-lesson .bank-row')).to_have_count(l['n'])
        passed('45 dars DOM integratsiyasi')
        assert not errors,errors;passed('DOM sinovlarida JS xatosi yo‘q');b.close()
except Exception as e:
    errors.append(str(e));print('FAIL',e,flush=True)
finally:(ROOT/'manba/testlar/bank/dom-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2)+'\n')
if errors:sys.exit(1)
