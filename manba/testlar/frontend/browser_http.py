'''Haqiqiy HTTP, GitHub Pages subpath, localStorage, service worker va oflayn reload sinovi.'''
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import json, os, sys, threading, http.server, functools, tempfile
ROOT=Path(__file__).resolve().parents[3]; HERE=Path(__file__).parent
checks=[];errors=[];server=None
try:
 class Handler(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
  def translate_path(self,path):
   from urllib.parse import urlsplit
   path=urlsplit(path).path
   if not path.startswith('/satrlab/'):return str(ROOT/'__404__')
   return super().translate_path(path[len('/satrlab'):])
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/satrlab/'
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);ctx=b.new_context(viewport={'width':1440,'height':900},accept_downloads=True);page=ctx.new_page();page.set_default_timeout(5000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  page.goto(url+'#/');expect(page.locator('.road-module')).to_have_count(8);checks.append('HTTP subpath va bosh sahifa')
  page.goto(url+'#/masala/cses-1753');page.get_by_label('Holat: String Matching').select_option('done');page.get_by_label('Shaxsiy izoh').fill('KMP');page.reload();expect(page.get_by_label('Shaxsiy izoh')).to_have_value('KMP');checks.append('real localStorage reload')
  page.goto(url+'#/shablonlar?id=prefix');ctx.grant_permissions(['clipboard-read','clipboard-write']);page.get_by_role('button',name='Nusxalash').click();assert 'def prefix' in page.evaluate('navigator.clipboard.readText()');checks.append('real clipboard')
  with page.expect_download() as dl:page.get_by_role('button',name='Eksport').click()
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'progress.json';dl.value.save_as(path);assert json.loads(path.read_text())['problems']['cses-1753']['status']=='done';page.locator('#import').set_input_files(path)
  checks.append('real JSON disk eksport/import')
  page.wait_for_function('!!navigator.serviceWorker.controller',timeout=10000);ctx.set_offline(True);page.reload();expect(page.locator('.template-preview')).to_be_visible();page.goto(url+'#/dars/kmp');expect(page.locator('.lesson-body')).to_be_visible();page.goto(url+'#/masalalar');expect(page.locator('.bank-row')).to_have_count(30);checks.append('real SW oflayn reload, dars, bank, shablon')
  assert not errors,errors;checks.append('konsol xatolari yo‘q');b.close()
except Exception as e:errors.append(str(e));print('HTTP FAIL',e,flush=True)
finally:
 if server:server.shutdown()
 (HERE/'http-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2)+'\n')
if errors:sys.exit(1)
