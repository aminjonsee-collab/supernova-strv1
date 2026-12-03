'''Ajratilgan Chromium DOM: buzilgan eski progress va import validatsiyasi.
Haqiqiy localStorage kvotasi/reload sinovi emas.
'''
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import json,re,os,tempfile
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).parent
checks=[];errors=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);page=b.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
 text=(ROOT/'index.html').read_text();scripts=re.findall(r'<script defer src="([^"]+)"></script>',text);styles=re.findall(r'<link rel="stylesheet" href="([^"]+)">',text);text=re.sub(r'<script defer src="[^"]+"></script>','',text);text=re.sub(r'<link[^>]+>','',text);page.set_content(text)
 state={'version':1,'theme':'dark','sessions':{'kmp':{'input':{'s':'ababa','p':'aba'},'index':1.5,'speed':9,'answers':{'1':True,'0':True,'abc':True}},'prefix':None,'zfunc':{'input':{'s':'!'}}},'lessons':{'encoding':{'status':'done','notes':'Saqlansin','revisitAt':'2026-02-31'}},'problems':{'cses-1753':{'status':'mastered','notes':'Saqlansin'}}}
 page.evaluate('''s=>{const m=new Map([['satrlab-viz-v1',JSON.stringify(s)]]);Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)||null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})}''',state)
 for css in styles:page.add_style_tag(content=(ROOT/css).read_text())
 for js in scripts:page.add_script_tag(content=(ROOT/js).read_text())
 expect(page.locator('.metric-strip a').first).to_contain_text('1 / 45');expect(page.locator('.metric-strip a').nth(1)).to_contain_text('1 / 481');checks.append('eski progress buzilgan seansdan mustaqil saqlanadi')
 page.evaluate("location.hash='#/viz/kmp'");expect(page.get_by_role('heading',name='Joriy qadam')).to_be_visible();saved=json.loads(page.evaluate("localStorage.getItem('satrlab-viz-v1')"));assert saved['sessions']['kmp']['index']==0 and saved['sessions']['kmp']['speed']==1;assert 'prefix' not in saved['sessions'] and 'zfunc' not in saved['sessions'];assert saved['lessons']['encoding']['revisitAt']=='';checks.append('kasr indeks, noto‘g‘ri tezlik, yaroqsiz sana va seanslar tozalandi')
 with tempfile.TemporaryDirectory() as d:
  f=Path(d)/'import.json';f.write_text(json.dumps(state));page.locator('#import').set_input_files(f);page.wait_for_function("document.getElementById('notice').textContent.includes('import qilindi')");saved=json.loads(page.evaluate("localStorage.getItem('satrlab-viz-v1')"));assert saved['problems']['cses-1753']['notes']=='Saqlansin' and saved['lessons']['encoding']['status']=='done';checks.append('bitta buzilgan seans yaroqli importni rad etmaydi')
  bad=Path(d)/'bad.json';bad.write_text(json.dumps({'version':1,'theme':'dark','sessions':[]}));page.locator('#import').set_input_files(bad);page.wait_for_function("document.getElementById('notice').textContent.includes('noto‘g‘ri')");assert json.loads(page.evaluate("localStorage.getItem('satrlab-viz-v1')"))==saved;checks.append('yaroqsiz envelope mavjud progressni almashtirmaydi')
 assert not errors,errors;checks.append('pageerror yo‘q');b.close()
(HERE/'storage-dom-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2)+'\n');print(checks)
