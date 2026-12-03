'''App import/export va route handler: in-memory DOM, test storage. HTTP/real localStorage emas.'''
import json,os,re,tempfile,sys
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[3];checks=[];errors=[]
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);ctx=b.new_context(accept_downloads=True);page=ctx.new_page();page.set_default_timeout(4000);page.on('pageerror',lambda e:errors.append(str(e)))
  text=(ROOT/'index.html').read_text();scripts=re.findall(r'<script defer src="([^"]+)"></script>',text);text=re.sub(r'<script defer src="[^"]+"></script>','',text);text=re.sub(r'<link[^>]+>','',text);page.set_content(text)
  page.evaluate('''()=>{const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)||null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}});}''')
  for js in scripts:page.add_script_tag(content=(ROOT/js).read_text())
  expect(page.get_by_role('heading',name='SatrLab — o‘quv yo‘li')).to_be_visible();checks.append('app boshlanishi')
  page.evaluate("location.hash='#/masala/cses-1753'");expect(page.get_by_role('heading',name='String Matching')).to_be_visible();checks.append('hash route')
  page.get_by_label('Holat: String Matching').select_option('done');page.get_by_label('Shaxsiy izoh').fill('Saqlangan');s=page.evaluate("JSON.parse(localStorage.getItem('satrlab-viz-v1'))");assert s['problems']['cses-1753']['notes']=='Saqlangan';checks.append('app save() test storage')
  # Blob eksportini haqiqiy yuklash o‘rniga brauzer ichida tutib tekshirish.
  page.evaluate('''()=>{window.exported=null;const orig=URL.createObjectURL;URL.createObjectURL=function(blob){blob.text().then(x=>window.exported=x);return orig.call(URL,blob);};const click=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){if(this.download==='satrlab-progress.json')return;return click.call(this);};}''')
  page.get_by_role('button',name='Eksport').click();page.wait_for_function('window.exported!==null');saved=json.loads(page.evaluate('exported'));assert saved['problems']['cses-1753']['status']=='done';checks.append('eksport Blob JSON')
  page.get_by_label('Holat: String Matching').select_option('blocked');
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'progress.json';f.write_text(json.dumps(saved));page.locator('#import').set_input_files(f);expect(page.get_by_label('Holat: String Matching')).to_have_value('done');checks.append('import File handler')
   old={'version':1,'theme':'light','sessions':{},'lessons':{'encoding':{'status':'done','notes':'eski'}}};f.write_text(json.dumps(old));page.locator('#import').set_input_files(f);expect(page.get_by_label('Holat: String Matching')).to_have_value('todo');assert page.evaluate("JSON.parse(localStorage.getItem('satrlab-viz-v1')).lessons.encoding.notes")== 'eski';checks.append('eski eksport mosligi')
  assert not errors,errors;b.close()
except Exception as e:errors.append(str(e))
finally:
 print(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2));(ROOT/'manba/testlar/bank/app-dom-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2)+'\n')
if errors:sys.exit(1)
