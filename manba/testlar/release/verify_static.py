#!/usr/bin/env python3
"""Build takrorlanuvchanligi, runtime asset yo‘llari va real HTTP server (urllib)."""
import ast,hashlib,http.server,json,re,subprocess,sys,threading,functools,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).parent
paths=['assets/js/content.js','assets/css/highlight.css','sw.js']
def hashes():return {x:hashlib.sha256((ROOT/x).read_bytes()).hexdigest() for x in paths}
subprocess.run([sys.executable,'manba/build.py'],cwd=ROOT,check=True,stdout=subprocess.DEVNULL);a=hashes();subprocess.run([sys.executable,'manba/build.py'],cwd=ROOT,check=True,stdout=subprocess.DEVNULL);assert a==hashes()
text=(ROOT/'index.html').read_text();sw=(ROOT/'sw.js').read_text();files=ast.literal_eval(re.search(r'const FILES=(\[.*?\]);',sw).group(1));assert len(set(files))==len(files)
for x in files:assert (ROOT/x).exists(),x
for x in re.findall(r'(?:src|href)="([^"#]+)"',text):assert (ROOT/x).exists(),x
manifest=json.loads((ROOT/'manifest.webmanifest').read_text());assert manifest['scope']=='./';assert manifest['start_url']=='./#/'
for icon in manifest['icons']:assert (ROOT/icon['src']).is_file()
assert (ROOT/'.nojekyll').is_file()
for js in (ROOT/'assets/js').glob('*.js'):subprocess.run(['node','--check',str(js)],check=True)
subprocess.run(['node','--check',str(ROOT/'sw.js')],check=True)
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def translate_path(self,path):
        from urllib.parse import urlsplit
        path=urlsplit(path).path
        if not path.startswith('/satrlab/'):return str(ROOT/'__404__')
        return super().translate_path(path[len('/satrlab'):])
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/satrlab/'
requests=[];error=None
try:
    for f in files+['./sw.js']:
        with urllib.request.urlopen(base+f[2:],timeout=5) as r:
            data=r.read();want=(ROOT/('index.html' if f=='./' else f[2:])).read_bytes();assert data==want;requests.append({'path':f,'status':r.status,'bytes':len(data),'content_type':r.headers.get('Content-Type')})
except Exception as e:error=str(e)
finally:server.shutdown()
result={'deterministic_build':True,'hashes':a,'cached_paths':len(files),'http_files':requests,'http_error':error,'node_syntax':'PASS','manifest':'PASS'};(HERE/'static-results.json').write_text(json.dumps(result,indent=2)+'\n');print('build, manifest, node syntax PASS; HTTP files',len(requests),'error',error)
