"""Statik fayllar, manifest va oldingi arxivning o‘zgarmaganini tekshirish."""
import json, pathlib, re, sys, zipfile, hashlib
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parents[3]
class Parser(HTMLParser):
    def __init__(self):super().__init__();self.paths=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='script' and 'src' in a:self.paths.append(a['src'])
        if tag=='link' and 'href' in a:self.paths.append(a['href'])
p=Parser();p.feed((ROOT/'index.html').read_text());manifest=json.loads((ROOT/'manifest.webmanifest').read_text());paths=p.paths+[i['src'] for i in manifest['icons']]+['index.html'];sw=(ROOT/'sw.js').read_text();cache=re.search(r'const FILES=(\[.*?\]);',sw).group(1);files=re.findall(r"'([^']+)'",cache);assert all((ROOT/f).exists() for f in files);assert all('./'+p in files for p in paths);assert (ROOT/'.nojekyll').exists();print('PASS: HTML, manifest va barcha',len(files),'kesh yo‘llari')
if len(sys.argv)>1:
    with zipfile.ZipFile(sys.argv[1]) as z:
        names=[n for n in z.namelist() if n.startswith('manba/') and not n.endswith('/')];assert all((ROOT/n).read_bytes()==z.read(n) for n in names);print('PASS:',len(names),'oldingi manba fayli baytma-bayt o‘zgarmagan')
