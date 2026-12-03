"""Darslar uchun haqiqiy Chromium smoke. CHROMIUM_PATH ixtiyoriy."""
import functools,http.server,threading,json,os,pathlib,tempfile
from playwright.sync_api import sync_playwright,expect
ROOT=pathlib.Path(__file__).resolve().parents[3]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
checks=[];errors=[]
def passed(name):checks.append(name);print('PASS',name,flush=True)
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
        context=browser.new_context(viewport={'width':1280,'height':900},permissions=['clipboard-read','clipboard-write'],accept_downloads=True)
        page=context.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        page.goto(url+'#/darslar',timeout=10000);expect(page.locator('.lesson-entry')).to_have_count(37);passed('37 dars katalogi')
        ids=page.evaluate('SatrContent.lessons.map(l=>l.id)')
        for id in ids:
            page.goto(url+'#/dars/'+id);expect(page.locator('.lesson-body h1')).to_be_visible();expect(page.locator('.quiz-question')).to_have_count(10);expect(page.locator('.lesson-code')).to_have_count(2);expect(page.locator('.foundation-lab')).to_be_visible();page.locator('.foundation-lab').get_by_role('button',name='Qayta hisoblash').click();expect(page.locator('.lab-result')).to_be_visible()
            expect(page.locator('.lesson-body details').first).to_be_visible();page.locator('.lesson-body details summary').first.click();expect(page.locator('.lesson-body details').first).to_have_attribute('open','')
            page.locator('.lesson-code').first.get_by_role('button',name='Java 21').click();page.locator('.lesson-code').first.locator('summary').click();expect(page.locator('.lesson-code').first.locator('details pre').first).to_be_visible()
        passed('37 marshrut, isbot, kod tablari, 370 savol')
        page.goto(url+'#/dars/encoding');first=page.locator('.quiz-question').first;first.get_by_role('button',name='128',exact=True).click();expect(page.locator('.quiz-score')).to_contain_text('Ball: 1 / 10');page.reload();expect(page.locator('.quiz-score')).to_contain_text('Ball: 1 / 10');passed('Test balli va reload')
        page.get_by_label('Holat',exact=True).select_option('revisit');page.get_by_label('Takrorlash sanasi').fill('2026-12-10');page.get_by_label('Shaxsiy izoh').fill('Unicode takrorlash');page.reload();expect(page.get_by_label('Holat',exact=True)).to_have_value('revisit');expect(page.get_by_label('Shaxsiy izoh')).to_have_value('Unicode takrorlash');passed('Holat, takrorlash sanasi, izoh')
        page.get_by_role('button',name='Qorong‘i mavzu').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(ROOT/'manba/testlar/combinatorics/mobile-dark.png'),full_page=False);passed('390px qorong‘i mobil')
        page.get_by_role('button',name='Yorug‘ mavzu').click();page.goto(url+'#/dars/window');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(ROOT/'manba/testlar/combinatorics/mobile-light.png'),full_page=False);passed('390px yorug‘ mobil')
        page.goto(url+'#/dars/encoding');page.locator('.lesson-code').first.get_by_role('button',name='Nusxalash').click();expect(page.get_by_text('Kod nusxalandi.')).to_be_visible();assert 'def solve' in page.evaluate('navigator.clipboard.readText()');passed('Clipboard')
        with page.expect_download() as d:page.get_by_role('button',name='Eksport').click()
        with tempfile.TemporaryDirectory() as td:
            f=pathlib.Path(td)/'progress.json';d.value.save_as(f);saved=json.loads(f.read_text());assert saved['lessons']['encoding']['status']=='revisit';page.get_by_label('Holat',exact=True).select_option('done');page.locator('#import').set_input_files(f);expect(page.get_by_label('Holat',exact=True)).to_have_value('revisit')
        passed('JSON eksport/import')
        page.goto(url+'#/lugat');page.get_by_label('Atamani qidiring').fill('Catalan');expect(page.locator('.glossary-list dt')).to_have_count(1);passed('Lug‘at qidiruvi')
        page.goto(url+'#/viz/kmp');expect(page.get_by_role('heading',name='Joriy qadam')).to_be_visible();page.get_by_role('button',name='Oldinga →').click();passed('Avvalgi vizualizator bilan integratsiya')
        page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller',timeout=10000);context.set_offline(True);page.reload();page.goto(url+'#/dars/lexsort');expect(page.locator('.lesson-body h1')).to_be_visible();passed('Oflayn darsga o‘tish')
        assert not errors,errors;passed('Konsolda xato yo‘q');browser.close()
except Exception as e:
    errors.append(str(e));print('BROWSER FAIL',str(e),flush=True)
finally:
    server.shutdown();(ROOT/'manba/testlar/combinatorics/browser-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2))
if errors:raise SystemExit(1)
