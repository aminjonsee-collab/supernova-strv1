#!/usr/bin/env python3
"""Deterministik birthday qidiruvi; bir modulli variantlar ehtimoliy ekanini ko‘rsatadi.
Kolliziya topilishi kutilgan: bu ikki modulli usulning mutlaq kafolati emas.
"""
import json,random,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).parent
M=1000000007; B=911382323
r=random.Random(20261204)
def h(s,m=M):
    v=0
    for c in s:v=(v*B+ord(c))%m
    return v
def collision(f):
    seen={}
    for i in range(200000):
        x=''.join(r.choices('abcdefghijklmnopqrstuvwxyz',k=12)); k=f(x)
        if k in seen and seen[k]!=x:return seen[k],x,i+1
        seen[k]=x
    raise AssertionError('Kolliziya topilmadi')
x,y,tries=collision(h); a,b,tries2=collision(lambda x:(pow(B,12,M)*h(x)-h(x[::-1]))%M); s=a+b[::-1]
assert h(x)==h(y) and x!=y and h(s)==h(s[::-1]) and s!=s[::-1]
assert h(x,1000000009)!=h(y,1000000009) and h(s,1000000009)!=h(s[::-1],1000000009)
cat={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
checks=[('hash-2d',['1 12',x,'1 12',y],'1','0'),('hash2d-double',['1 12',x,'1 12',y],'0','0'),('segment-hash',[s,'1','2 0 24'],'YES','NO'),('segment-double-hash',[s,'1','2 0 24'],'NO','NO'),('rk-rolling',[x,y],'',''),('rabin-karp',[x,y],'',''),('hash',[x+y,'1','0 12 12 24'],'NO','NO'),('hash-mersenne',[x+y,'1','0 12 12 24'],'NO','NO')]
rows=[]
for id,a,expected,exact in checks:
    with tempfile.TemporaryDirectory() as d:
        p=cat[id];subprocess.run(['javac','--release','21','-encoding','UTF-8','-d',d,str(ROOT/p['java'])],check=True)
        for lang,cmd in [('python',[sys.executable,str(ROOT/p['python'])]),('java',['java','-cp',d,'Main'])]:
            actual=subprocess.run(cmd,input='\n'.join(a)+'\n',text=True,capture_output=True,check=True).stdout.removesuffix('\n')
            assert actual==expected,(id,lang,actual,expected)
            rows.append({'id':id,'lang':lang,'actual':actual,'exact':exact,'classification':'expected-single-mod-collision' if actual!=exact else 'matches-exact'})
result={'pair':[x,y],'pair_hash':h(x),'pair_trials':tries,'nonpalindrome':s,'pal_hash':h(s),'pal_trials':tries2,'checks':rows}
(HERE/'anti-hash-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
