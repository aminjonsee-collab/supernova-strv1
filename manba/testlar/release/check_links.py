#!/usr/bin/env python3
"""Tarmoq mavjud bo‘lsa 481 rasmiy URL uchun HTTP preflight va sahifa sarlavhasi.
200 status masala yoki Premium bo‘lmaganlikning kafolati emas.
"""
import concurrent.futures,html,json,re,socket,urllib.request,urllib.error,time
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).parent
problems=[p for n in ('cf','ac','cses','lc') for p in json.loads((ROOT/'masalalar'/f'{n}.json').read_text())]
hosts={}
for host in sorted({urlparse(p['url']).hostname for p in problems}):
    try:socket.getaddrinfo(host,443);hosts[host]=None
    except OSError as e:hosts[host]=str(e)
def norm(s):return re.sub(r'[^a-z0-9]+',' ',html.unescape(s).lower()).strip()
def check(p):
    host=urlparse(p['url']).hostname;row={'id':p['id'],'url':p['url'],'http':None,'title':None,'premium':'unknown' if p['source']=='lc' else 'not-applicable'}
    if hosts[host]:return {**row,'status':'blocked-dns','error':hosts[host]}
    try:
        req=urllib.request.Request(p['url'],headers={'User-Agent':'SatrLab-release-link-check/1.0'})
        with urllib.request.urlopen(req,timeout=15) as r:
            text=r.read(400000).decode('utf8',errors='replace');m=re.search(r'<title[^>]*>(.*?)</title>',text,re.I|re.S);title=html.unescape(m.group(1)).strip() if m else ''
            row.update(http=r.status,title=title,final_url=r.url,status='title-match' if norm(p['title']) in norm(title) else 'manual-review')
    except urllib.error.HTTPError as e:row.update(http=e.code,status='manual-review',error=str(e))
    except Exception as e:row.update(status='network-error',error=str(e))
    return row
# Small concurrency; no authentication or bypassing rate limits.
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(check,problems))
(HERE/'link-http-results.json').write_text(json.dumps({'host_dns':hosts,'results':rows},ensure_ascii=False,indent=2)+'\n')
from collections import Counter
print(Counter(r['status'] for r in rows))
