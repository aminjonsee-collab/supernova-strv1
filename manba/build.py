#!/usr/bin/env python3
"""Markdown, kod, savollar, masalalar va lug‘atni statik saytga yig‘adi.
Ishonchli mahalliy manba fayllarini tahrirlang; tashqi HTML import qilmang.
"""
import hashlib, html, json, re, runpy
from collections import Counter
from urllib.parse import urlparse
from pathlib import Path
from html.parser import HTMLParser
import mistune
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.lexers.special import TextLexer

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'manba'

def load(path):
    return json.loads(path.read_text(encoding='utf8'))

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf8')

class Renderer(mistune.HTMLRenderer):
    def __init__(self):
        # Manba faqat loyiha muallifining ishonchli Markdown fayllari.
        super().__init__(escape=False)
        self.toc = []
    def heading(self, text, level, **attrs):
        ident = 'bolim-' + str(len(self.toc)+1) if level > 1 else 'dars-sarlavha'
        if level > 1:
            self.toc.append({'id': ident, 'text': html.unescape(re.sub('<[^>]+>', '', text)), 'level': level})
        return f'<h{level} id="{ident}">{text}</h{level}>\n'
    def block_code(self, code, info=None):
        return color_code(code, (info or 'text').split()[0])

def color_code(code, language):
    try: lexer = get_lexer_by_name(language)
    except Exception: lexer = TextLexer()
    return highlight(code, lexer, HtmlFormatter(cssclass='highlight'))

class Prose(HTMLParser):
    def __init__(self): super().__init__(); self.depth=0; self.parts=[]
    def handle_starttag(self, tag, attrs):
        if tag in ('pre','code'): self.depth+=1
    def handle_endtag(self, tag):
        if tag in ('pre','code'): self.depth-=1
    def handle_data(self, data):
        if self.depth==0: self.parts.append(data)

def word_count(text):
    return len(re.findall(r"[^\W\d_]+(?:[‘’'ʻʼ-][^\W\d_]+)*", text, flags=re.UNICODE))

def main():
    curriculum=load(SOURCE/'curriculum.json')
    programs={}
    for name in ('catalog.json','catalog-qoshimcha.json'):
        if (SOURCE/name).exists():
            for item in load(SOURCE/name):
                assert item['id'] not in programs, item['id']
                programs[item['id']]=item
    lessons=[]; seen=set()
    for module in curriculum['modules']:
        for meta in module['lessons']:
            ident=meta['id']; assert re.fullmatch(r'[a-z0-9-]+',ident) and ident not in seen;seen.add(ident)
            raw=(SOURCE/meta['markdown']).read_text(encoding='utf8')
            renderer=Renderer(); markdown=mistune.create_markdown(renderer=renderer,plugins=['table','strikethrough'])
            rendered=markdown(raw)
            quiz=load(SOURCE/meta['quiz']); assert 8<=len(quiz)<=12
            assert len({q['id'] for q in quiz})==len(quiz)
            for q in quiz:
                assert len(q['options'])==4 and len(set(q['options']))==4 and 0<=q['correct']<4 and q['explanation']
            prose=Prose();prose.feed(rendered)
            theory=word_count(' '.join(prose.parts))
            quiz_words=word_count(' '.join(q['question']+' '+' '.join(q['options'])+' '+q['explanation'] for q in quiz))
            total=theory+quiz_words
            assert 1500<=theory<=2500 and 1500<=total<=2500, (ident,theory,total)
            snippets=[]
            for pid in meta['programs']:
                p=programs[pid]; d=(SOURCE/p['python']).parent
                java_source=(SOURCE/p['java']).read_text(encoding='utf8')
                # solve() va oldingi yordamchi funksiyalarni ko‘rsatish; to‘liq Java fayli ham mavjud.
                start=java_source.index('    static String solve(')
                end=java_source.index('    public static void main(',start)
                core=java_source[start:end].rstrip()
                core=re.sub(r'(?m)^    // (?:Kiritish bloki|UTF-8 qatorlarini).*\Z','',core).rstrip()
                snippets.append({'javaCoreHtml':color_code(core,'java'),'id':pid,'title':p['title'],'format':p['format'],'complexity':p['complexity'],
                    'sampleInput':(d/'input.txt').read_text(encoding='utf8'), 'sampleOutput':(d/'output.txt').read_text(encoding='utf8'),
                    'languages':{lang:{'source':(SOURCE/p[lang]).read_text(encoding='utf8'), 'html':color_code((SOURCE/p[lang]).read_text(encoding='utf8'),lang)} for lang in ('python','java')}})
            assert len(snippets)>=2
            lessons.append({**meta,'module':module['id'],'moduleTitle':module['title'],'html':rendered,'toc':renderer.toc,'theoryWords':theory,'words':total,'questions':quiz,'snippets':snippets})
            print(f"{ident:15} nazariya={theory}, test bilan={total}, {len(quiz)} test, {len(snippets)*2} dastur")
    runpy.run_path(str(SOURCE/'masalalar/build_bank.py'))['build']()
    problems=[]
    for p in sorted((SOURCE/'masalalar').glob('*.json')):
        data=load(p); assert isinstance(data,list),p;problems.extend(data)
    assert len(problems)>=450 and len({p['id'] for p in problems})==len(problems)
    domains={'cf':'codeforces.com','ac':'atcoder.jp','cses':'cses.fi','lc':'leetcode.com'}
    counts=Counter()
    for p in problems:
        assert p['difficulty'] in ('easy','medium','hard') and p['hint'] and p['analysis'] and p['sources'],p['id']
        assert urlparse(p['url']).scheme=='https' and urlparse(p['url']).netloc==domains[p['source']],p['url']
        assert set(p['lessonIds'])<=seen and len(p['lessonIds'])==len(set(p['lessonIds'])),p['id']
        counts.update(p['lessonIds'])
    for l in lessons:
        assert 10<=counts[l['id']]<=20,(l['id'],counts[l['id']])
        l['problemIds']=[p['id'] for p in problems if l['id'] in p['lessonIds']]
    glossary=load(SOURCE/'lugat.json') if (SOURCE/'lugat.json').exists() else []
    data={'version':1,'curriculum':curriculum,'lessons':lessons,'problems':problems,'glossary':glossary}
    write(ROOT/'assets/js/content.js','// build.py yaratgan fayl; qo‘lda o‘zgartirmang.\nwindow.SatrContent = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
    # Pygments CSS: ikkala mavzuga alohida ranglar, tarmoqdan yuklanmaydi.
    light=HtmlFormatter(style='friendly').get_style_defs('html:not([data-theme=dark]) .highlight')
    dark=HtmlFormatter(style='monokai').get_style_defs('html[data-theme=dark] .highlight')
    write(ROOT/'assets/css/highlight.css',light+'\n'+dark+'\n')
    # Faqat ommaga xizmat qilinadigan sayt fayllari; manba va testlar runtime uchun kerak emas.
    files=['./','./index.html','./manifest.webmanifest']+['./'+str(p.relative_to(ROOT)).replace('\\','/') for p in sorted((ROOT/'assets').rglob('*')) if p.is_file()]
    digest=hashlib.sha256()
    digest.update((SOURCE/'sw-template.js').read_bytes())
    for f in files[1:]: digest.update(f.encode());digest.update((ROOT/f).read_bytes())
    cache='satrlab-'+digest.hexdigest()[:16]
    sw=(SOURCE/'sw-template.js').read_text(encoding='utf8').replace('__CACHE__',cache).replace('__FILES__',repr(files))
    write(ROOT/'sw.js',sw)
    print(f'Build: {len(lessons)} dars, {len(glossary)} atama, {len(problems)} masala, {len(files)} kesh yo‘li; {cache}')

if __name__=='__main__':main()
