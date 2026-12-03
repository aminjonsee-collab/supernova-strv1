'''Font installer mantiqini sun’iy tar ma’lumotlari bilan sinaydi; haqiqiy shrift yuklamaydi.'''
import importlib.util, io, tarfile, tempfile, json
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]
spec=importlib.util.spec_from_file_location('font_setup',ROOT/'manba/install_fonts.py'); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)

def package(name,weights):
    f=io.BytesIO()
    with tarfile.open(fileobj=f,mode='w:gz') as t:
        def put(n,b):
            a=tarfile.TarInfo('package/'+n);a.size=len(b);t.addfile(a,io.BytesIO(b))
        put('LICENSE',b'test license only')
        for w in weights:
            css=[]
            for s in ('latin','latin-ext'):
                n=f'{name}-{s}-{w}-normal.woff2';put('files/'+n,b'wOF2synthetic-test-only');css.append('@font-face{src:url(./files/'+n+');unicode-range:U+0000-00FF;}')
            put(f'{w}.css','\n'.join(css).encode())
    return f.getvalue()
with tempfile.TemporaryDirectory() as d:
    mod.ROOT=Path(d);mod.FONTS=mod.ROOT/'assets/fonts';(mod.ROOT/'assets/css').mkdir(parents=True)
    mod.fetch=lambda url:next(package(n,w) for n,v,w in mod.PACKAGES if f'/{n}-{v}.tgz' in url)
    mod.install();css=(mod.ROOT/'assets/css/fonts.css').read_text();assert css.count('@font-face')==10;assert len(list(mod.FONTS.glob('*.woff2')))==10;assert len(list(mod.FONTS.glob('*LICENSE.txt')))==2;assert 'https://' not in css and "font-display:swap" in css;assert "unicode-range:" in css
    mod.fetch=lambda u:b'broken';before=css
    try:mod.install();raise AssertionError('invalid archive accepted')
    except tarfile.ReadError:pass
    assert (mod.ROOT/'assets/css/fonts.css').read_text()==before
result={'passed':['10 mahalliy WOFF2 yo‘li (sun’iy tar)','2 litsenziya fayli','unicode-range va font-display','yaroqsiz arxivda oldingi CSS saqlanadi'],'actualNetworkDownload':False};(HERE/'font-setup-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(result)
