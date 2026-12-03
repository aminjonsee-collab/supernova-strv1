#!/usr/bin/env python3
"""Ixtiyoriy bir martalik shrift o‘rnatish (internet kerak). Runtime CDN yo‘q.
Fontsource paketlaridan faqat WOFF2 va litsenziyani oladi; npm talab qilinmaydi.
"""
from pathlib import Path
import io, tarfile, urllib.request

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / 'assets/fonts'
PACKAGES = [('inter', '5.2.6', (400, 600, 700)), ('jetbrains-mono', '5.1.1', (400, 600))]

def fetch(url):
    with urllib.request.urlopen(url, timeout=45) as r:
        return r.read()

def install():
    pending = {}
    css = []
    for name, version, weights in PACKAGES:
        url = f'https://registry.npmjs.org/@fontsource/{name}/-/{name}-{version}.tgz'
        with tarfile.open(fileobj=io.BytesIO(fetch(url)), mode='r:gz') as tar:
            license_data = tar.extractfile('package/LICENSE').read()
            pending[f'{name}-LICENSE.txt'] = license_data
            family = 'Satr Inter' if name == 'inter' else 'Satr Mono'
            for subset in ('latin', 'latin-ext'):
                for weight in weights:
                    filename = f'{name}-{subset}-{weight}-normal.woff2'
                    data = tar.extractfile('package/files/'+filename).read()
                    if data[:4] != b'wOF2':
                        raise ValueError('WOFF2 imzosi noto‘g‘ri: '+filename)
                    pending[filename] = data
                    # Unicode diapazonlari Fontsource CSS faylidan olinadi.
                    source_css = tar.extractfile(f'package/{weight}.css').read().decode('utf8')
                    import re
                    blocks = re.findall(r'@font-face\s*\{[^}]+\}', source_css)
                    for block in blocks:
                        if filename in block:
                            ranges = re.search(r'unicode-range\s*:\s*([^;]+);',block)
                            range_css = f'unicode-range:{ranges.group(1)};' if ranges else ''
                            css.append(f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};font-display:swap;src:url('../fonts/{filename}') format('woff2');{range_css}}}")
                            break
                    else: raise ValueError('Fontsource CSS mos kelmadi: '+filename)
    # Faqat hammasi to‘liq yuklangach yozamiz; xato bo‘lsa oldingi CSS qoladi.
    FONTS.mkdir(parents=True, exist_ok=True)
    for name, data in pending.items(): (FONTS/name).write_bytes(data)
    css.append(":root{--font-ui:'Satr Inter',system-ui,-apple-system,'Segoe UI',sans-serif;--font-code:'Satr Mono',ui-monospace,Consolas,monospace}")
    (ROOT/'assets/css/fonts.css').write_text('\n'.join(css)+'\n', encoding='utf8')
    print('Mahalliy WOFF2 o‘rnatildi. Endi python manba/build.py ni bajaring.')

if __name__=='__main__': install()
