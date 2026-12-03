'''Haqiqiy Chromium integratsiya testi (server va brauzer mahalliy).'''
import functools,http.server,threading,json,os,pathlib,tempfile,sys
ROOT=pathlib.Path(__file__).resolve().parents[3]
checks=[];errors=[];server=None
try:
    from playwright.sync_api import sync_playwright,expect
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args):pass
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    def passed(s):checks.append(s);print('PASS',s,flush=True)
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
        ctx=browser.new_context(viewport={'width':1440,'height':900},accept_downloads=True);page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        page.goto(url+'#/masalalar',timeout=10000);expect(page.locator('.bank-row')).to_have_count(30);passed('bank va paginatsiya')
        page.get_by_label('Manba',exact=True).select_option('cses');expect(page.locator('.bank-row')).to_have_count(30);page.get_by_label('Qidirish',exact=True).fill('1753');expect(page.locator('.bank-row')).to_have_count(1);passed('birgalikda filtrlar')
        page.locator('.bank-row a').first.click();expect(page.get_by_role('heading',name='String Matching')).to_be_visible();expect(page.get_by_text('Yashirin yechim tahlili')).to_be_visible();page.get_by_text('Yashirin yechim tahlili').click();expect(page.locator('details[open]')).to_have_count(1);passed('masala sahifasi va yashirin tahlil')
        page.get_by_label('Holat: String Matching').select_option('blocked');page.get_by_label('Shaxsiy izoh').fill('KMP mashqi');page.get_by_label('Takrorlash sanasi').fill('2020-01-01');page.reload();expect(page.get_by_label('Shaxsiy izoh')).to_have_value('KMP mashqi');expect(page.get_by_label('Holat: String Matching')).to_have_value('blocked');passed('reload, holat, sana, izoh')
        page.goto(url+'#/doska');page.get_by_label('Qidirish',exact=True).fill('cses-1753');card=page.locator('[data-key="problem:cses-1753"]');expect(card).to_have_count(1);card.locator('.bank-drag-handle').drag_to(page.locator('[data-status="in_progress"] h2'));expect(page.locator('[data-status="in_progress"] [data-key="problem:cses-1753"]')).to_have_count(1);passed('desktop drag-and-drop')
        page.set_viewport_size({'width':390,'height':844});page.get_by_label('Holat: String Matching').select_option('revisit');expect(page.locator('[data-status="revisit"] [data-key="problem:cses-1753"]')).to_have_count(1);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');passed('mobil select, overflow')
        page.get_by_role('button',name='Qorong‘i mavzu').click();page.screenshot(path=str(ROOT/'manba/testlar/bank/mobile-dark.png'));passed('mobil qorong‘i')
        page.goto(url+'#/');expect(page.get_by_role('heading',name='Bugungi va kechikkan takrorlashlar (1)')).to_be_visible();passed('bugungi takrorlash')
        page.goto(url+'#/statistika');expect(page.get_by_role('heading',name='O‘quv statistikasi')).to_be_visible();passed('statistika')
        with page.expect_download() as d:page.get_by_role('button',name='Eksport').click()
        with tempfile.TemporaryDirectory() as td:
            f=pathlib.Path(td)/'progress.json';d.value.save_as(f);saved=json.loads(f.read_text());assert saved['problems']['cses-1753']['status']=='revisit';assert len(saved['problems']['cses-1753']['history'])==3
            page.goto(url+'#/masala/cses-1753');page.get_by_label('Holat: String Matching').select_option('mastered');page.locator('#import').set_input_files(f);expect(page.get_by_label('Holat: String Matching')).to_have_value('revisit')
        passed('JSON export/import va tarix')
        for l in page.evaluate('SatrContent.lessons.map(l=>({id:l.id,n:l.problemIds.length}))'):
            page.goto(url+'#/dars/'+l['id']);expect(page.locator('.bank-lesson .bank-row')).to_have_count(l['n'])
        passed('45 darsga biriktirilgan masalalar')
        page.goto(url+'#/viz/kmp');expect(page.get_by_role('heading',name='Joriy qadam')).to_be_visible();passed('avvalgi vizualizator')
        page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller',timeout=10000);ctx.set_offline(True);page.reload();page.goto(url+'#/masalalar');expect(page.locator('.bank-row')).to_have_count(30);passed('oflayn bank')
        assert not errors,errors;passed('konsolda xato yo‘q');browser.close()
except Exception as e:
    errors.append(str(e));print('BROWSER FAIL',e,flush=True)
finally:
    if server:server.shutdown()
    (ROOT/'manba/testlar/bank/browser-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2)+'\n')
if errors:sys.exit(1)
