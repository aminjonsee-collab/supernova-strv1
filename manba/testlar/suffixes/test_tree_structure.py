import importlib.util,itertools,random,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
p=Path(__file__).resolve().parents[2]/'kodlar-qoshimcha/ukkonen/main.py'
spec=importlib.util.spec_from_file_location('ukkonen',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def check(s):
    t,start,end,link,go=m.tree(s);labels={};leaves=[]
    def walk(v,p):
        assert v not in labels;labels[v]=p
        if not go[v]:leaves.append(p)
        elif v:assert len(go[v])>=2
        for c,u in go[v].items():
            r=len(t)-1 if end[u]<0 else end[u]
            assert 0<=start[u]<=r<len(t) and t[start[u]]==c
            walk(u,p+t[start[u]:r+1])
    walk(0,'');assert len(labels)==len(go);assert sorted(leaves)==sorted(t[i:] for i in range(len(t)))
    for v in range(1,len(go)):
        if go[v]:assert labels[link[v]]==labels[v][1:]
    assert len(go)<=(2 if len(t)==1 else 2*len(t)-1)
count=0
for n in range(9):
    for a in itertools.product('ab',repeat=n):check(''.join(a));count+=1
r=random.Random(45)
for _ in range(100):check(''.join(r.choices('abcd',k=r.randrange(1,40))))
report={'exhaustive':count,'random':100,'status':'PASS'}
Path(__file__).with_name('tree-results.json').write_text(json.dumps(report,indent=2));print(report)
