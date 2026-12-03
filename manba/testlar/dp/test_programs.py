#!/usr/bin/env python3
"""4.7 darslaridagi 10 juft dastur uchun mustaqil oracle, CLI va benchmark."""
import base64, functools, importlib.util, itertools, json, os, platform, random, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from run import RUNNER
CAT={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
from cases import case as oldcase, benchmark as oldbench
IDS=['lcs','lcs-linear','edit-distance','hirschberg-edit','distinct-subseq','subseq-target-count','wildcard','regex-dp','subseq-automaton','subseq-sparse']
import re, fnmatch

def subseq(t,s):
    it=iter(s);return all(c in it for c in t)
def edit(s,t):
    @functools.cache
    def f(i,j):
        if i==len(s):return len(t)-j
        if j==len(t):return len(s)-i
        return min(1+f(i+1,j),1+f(i,j+1),(s[i]!=t[j])+f(i+1,j+1))
    return f(0,0)
def allsubs(s):return {''.join(c for i,c in enumerate(s) if mask>>i&1) for mask in range(1<<len(s))}
def valid(id,a,out):
    s=a[0];t=a[1] if len(a)>1 else ''
    if id in ('lcs','lcs-linear'):
        want=max(map(len,allsubs(s)&allsubs(t)))
        if id=='lcs-linear':return out==str(want)
        l,w=out.split('\n');return int(l)==want==len(w) and subseq(w,s) and subseq(w,t)
    if id in ('edit-distance','hirschberg-edit'):
        want=edit(s,t)
        if id=='edit-distance':return out==str(want)
        d,x,y=out.split('\n');return int(d)==want and len(x)==len(y) and x.replace('-','')==s and y.replace('-','')==t and all(c!='-' or z!='-' for c,z in zip(x,y)) and sum(c!=z for c,z in zip(x,y))==want
    if id=='distinct-subseq':return out==str(len(allsubs(s))-1)
    if id=='subseq-target-count':return out==str(sum(''.join(c for i,c in enumerate(s) if mask>>i&1)==t for mask in range(1<<len(s))))
    if id=='wildcard':return out==('YES' if fnmatch.fnmatchcase(s,t) else 'NO')
    if id=='regex-dp':return out==('YES' if re.fullmatch(t,s) else 'NO')
    return out=='\n'.join('YES' if subseq(p,s) else 'NO' for p in a[2:])
def case(id,r):
    word=lambda:''.join(r.choices('abc',k=r.randrange(9)))
    s,t=word(),word()
    if id=='distinct-subseq':return [s]
    if id=='wildcard':t=''.join(r.choices('abc?*',k=r.randrange(9)))
    if id=='regex-dp':t=''.join(r.choice('abc.')+r.choice(['','*']) for _ in range(r.randrange(6)))
    if id in ('subseq-automaton','subseq-sparse'):return [s,'5',*[word() for _ in range(5)]]
    return [s,t]
def special(id):
    if id=='distinct-subseq':return [[s] for s in ('','a','aaaa','abc','abca')]
    if id in ('subseq-automaton','subseq-sparse'):return [[s,'4','','a','aa','b'] for s in ('','a','aaaa','abc','abca')]
    if id=='wildcard':return [['','*'],['','?'],['a',''],['abc','**?*'],['a','a*']]
    if id=='regex-dp':return [['','a*'],['','.*a*'],['a',''],['abc','.*'],['aaa','a*a']]
    return [['',''],['','abc'],['abc',''],['aaaa','aa'],['abc','bca'],['a','bbb'],['bbb','a']]
def benchmark(id):
    r=random.Random(47);word=lambda n:''.join(r.choices('abcd',k=n))
    if id=='distinct-subseq':return [word(200000)],'n=200000'
    if id in ('subseq-automaton','subseq-sparse'):return [word(50000),'10000',*[word(20) for _ in range(10000)]],'n=50000, q=10000, m=20'
    if id=='wildcard':return [word(1500),'*?a'*500],'n=m=1500'
    if id=='regex-dp':return [word(1500),'a*.*b*'*250],'n=m=1500'
    return [word(1500),word(1500)],'n=m=1500'
def main():
    rows=[]
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td);files=[]
        for i,id in enumerate(IDS):
            path=tmp/f'a{i}'/'Main.java';path.parent.mkdir();path.write_text(f'package a{i};\n'+(ROOT/CAT[id]['java']).read_text());files.append(str(path))
        (tmp/'Runner.java').write_text(RUNNER);subprocess.run(['javac','-encoding','UTF-8','--release','21','-d',td,*files,str(tmp/'Runner.java')],check=True)
        proc=subprocess.Popen(['java','-Xmx768m','-cp',td,'Runner'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,encoding='utf8',bufsize=1)
        def jrun(i,a):
            proc.stdin.write(f'a{i}\n{len(a)}\n'+''.join(base64.b64encode(x.encode()).decode()+'\n' for x in a));proc.stdin.flush();line=proc.stdout.readline().rstrip('\n');dt,_,out=line.partition(' ')
            assert dt, 'Java runner closed';return base64.b64decode(out).decode(),int(dt)/1e6
        try:
            for i,id in enumerate(IDS):
                p=ROOT/CAT[id]['python'];spec=importlib.util.spec_from_file_location(f'm{i}',p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);r=random.Random(20261203+i)
                for k in range(100):
                    a=case(id,r);pout=mod.solve(a);jout=jrun(i,a)[0];assert valid(id,a,pout),(id,'Python',a,pout);assert valid(id,a,jout),(id,'Java',a,jout)
                exhaustive=0
                for a in special(id):
                    assert valid(id,a,mod.solve(a)),(id,'Python special',a);assert valid(id,a,jrun(i,a)[0]),(id,'Java special',a)
                raw=(p.parent/'input.txt').read_text();want=(p.parent/'output.txt').read_text().removesuffix('\n')
                for lang,cmd in [('Python',[sys.executable,str(p)]),('Java',['java','-cp',td,f'a{i}.Main'])]:
                    out=subprocess.run(cmd,input=raw,text=True,encoding='utf8',capture_output=True,check=True,timeout=20).stdout.removesuffix('\n');assert out==want,(id,lang,'sample',out,want)
                row={'id':id,'python_random':100,'java_random':100,'cli_samples':2,'special_per_language':len(special(id)),'exhaustive_per_language':exhaustive};b=benchmark(id)
                if b:
                    a,desc=b;t=time.perf_counter();py=mod.solve(a);pms=(time.perf_counter()-t)*1000;j,jms=jrun(i,a);assert j==py,(id,'benchmark mismatch')
                    
                    row.update(benchmark=desc,python_ms=round(pms,3),java_ms=round(jms,3),benchmark_equal=True)
                rows.append(row);print('PASS',id,row,flush=True)
        finally:proc.stdin.close();proc.wait(timeout=30)
    result={'python':platform.python_version(),'java':subprocess.run(['java','-version'],capture_output=True,text=True).stderr.splitlines()[0],'random_per_language':100,'method':'100 ta mustaqil oracle sinovi, maxsus testlar va CLI namuna. Yangi dasturlar uchun solve() vaqti: I/O va JVM start kirmaydi; katta testlarda tillararo javoblar solishtirildi.','results':rows}
    (Path(__file__).parent/'program-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
