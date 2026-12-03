"""Chromium smoke, responsive, saqlash, ulashish va oflayn tekshiruvlari."""
import json, os, threading, functools, http.server, pathlib, tempfile
from playwright.sync_api import sync_playwright, expect
ROOT=pathlib.Path(__file__).resolve().parents[3]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
checks=[]; errors=[]
def passed(name): checks.append(name); print('PASS',name,flush=True)
try:
 with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    context=browser.new_context(viewport={'width':1280,'height':900},permissions=['clipboard-read','clipboard-write'],accept_downloads=True)
    page=context.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
    page.goto(url);expect(page.locator('.catalog a')).to_have_count(20);passed('20 ta algoritm katalogi')
    ids=page.evaluate('Object.keys(SatrAlgorithms.defs)')
    for id in ids:
        page.goto(url+'#/viz/'+id);expect(page.get_by_role('heading',name='Joriy qadam')).to_be_visible();page.get_by_role('button',name='Oldinga →').click();page.get_by_role('button',name='Oxiriga ⏭').click();expect(page.get_by_role('heading',name='Yakuniy natija')).to_be_visible();page.get_by_role('button',name='Namuna 2').click();expect(page.get_by_role('heading',name='Joriy qadam')).to_be_visible()
    passed('20 marshrut, 40 namuna va yakuniy natijalar')
    page.goto(url+'#/viz/prefix');page.get_by_role('button',name='Namuna 1').click();page.locator('#field-s').fill('aaaaa');page.get_by_role('button',name='Qayta hisoblash').click();page.locator('h1').click();page.keyboard.press('ArrowRight');expect(page.locator('.slider')).to_have_value('1');page.keyboard.press('End');expect(page.get_by_role('heading',name='Yakuniy natija')).to_be_visible();page.keyboard.press('Home');expect(page.locator('.slider')).to_have_value('0');passed('Klaviatura va qadamlar')
    page.get_by_label('Ijro tezligi').select_option('4');page.get_by_role('button',name='▶ Ijro').click();page.wait_for_timeout(550);assert int(page.locator('.slider').input_value())>0;page.get_by_role('button',name='⏸ To‘xtatish').click();passed('Avtomatik ijro va tezlik')
    q=page.evaluate("SatrAlgorithms.trace('prefix',{s:'aaaaa'}).frames.findIndex(f=>f.predict)")
    page.locator('.slider').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',q-1);page.get_by_label('Bashorat rejimi').check();ans=page.evaluate("SatrAlgorithms.trace('prefix',{s:'aaaaa'}).frames.find(f=>f.predict).predict.answer");page.get_by_label('Bashorat javobi').fill(str(ans));page.get_by_role('button',name='Tekshirish').click();expect(page.get_by_text('Ball: 1 / 1')).to_be_visible();page.reload();expect(page.get_by_text('Ball: 1 / 1')).to_be_visible();passed('Bashorat va localStorage tiklash')
    page.get_by_role('button',name='Havola ulashish').click();expect(page.get_by_text('Havola nusxalandi.')).to_be_visible();shared=page.evaluate('navigator.clipboard.readText()');assert 'data=' in shared;page.goto(shared);expect(page.locator('#field-s')).to_have_value('aaaaa');expect(page.locator('.slider')).to_have_value(str(q-1));passed('Havola orqali satr va qadamni tiklash')
    page.get_by_role('button',name='Namuna 1').click();page.locator('#field-s').fill('A!');page.get_by_role('button',name='Qayta hisoblash').click();expect(page.locator('.error')).to_contain_text('a–z');passed('Noto‘g‘ri kirishni rad etish')
    page.get_by_role('button',name='Namuna 2').click();page.get_by_role('button',name='Qorong‘i mavzu').click();expect(page.locator('html')).to_have_attribute('data-theme','dark');
    with page.expect_download() as d:page.get_by_role('button',name='Eksport').click()
    with tempfile.TemporaryDirectory() as td:
        f=pathlib.Path(td)/'export.json';d.value.save_as(f);data=json.loads(f.read_text());assert data['theme']=='dark';page.get_by_role('button',name='Yorug‘ mavzu').click();page.locator('#import').set_input_files(f);expect(page.locator('html')).to_have_attribute('data-theme','dark');
    passed('JSON eksport/import va mavzu')
    page.set_viewport_size({'width':390,'height':844});page.goto(url+'#/viz/kmp');page.get_by_role('button',name='Namuna 1').click();page.get_by_role('button',name='Oldinga →').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(ROOT/'manba/testlar/visualizers/mobile-dark.png'),full_page=True);passed('390px qorong‘i mobil ko‘rinish')
    page.goto(url+'#/viz/lcs');page.get_by_role('button',name='Namuna 1').click();page.locator('.slider').evaluate('(e)=>{e.value=5;e.dispatchEvent(new Event("input"))}');expect(page.locator('.matrix')).to_be_visible();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(ROOT/'manba/testlar/visualizers/mobile-dp.png'),full_page=True);passed('390px DP jadvali')
    page.set_viewport_size({'width':1280,'height':900});page.goto(url+'#/viz/aho-corasick');page.get_by_role('button',name='Namuna 1').click();page.locator('.slider').evaluate('(e)=>{e.value=25;e.dispatchEvent(new Event("input"))}');expect(page.locator('svg.graph')).to_be_visible();page.screenshot(path=str(ROOT/'manba/testlar/visualizers/desktop-graph.png'),full_page=True);passed('Aho–Corasick grafik')
    page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller');context.set_offline(True);page.reload();expect(page.get_by_role('heading',name='Joriy qadam')).to_be_visible();page.goto(url+'#/viz/manacher');page.get_by_role('button',name='Namuna 1').click();page.get_by_role('button',name='Oxiriga ⏭').click();expect(page.get_by_role('heading',name='Yakuniy natija')).to_be_visible();passed('Tarmoq uzilganda qayta yuklash va boshqa algoritm')
    assert not errors,errors;passed('Konsolda xato yo‘q');browser.close()
except Exception as e:
 errors.append(str(e))
 raise
finally:
 server.shutdown();(ROOT/'manba/testlar/visualizers/browser-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2))
