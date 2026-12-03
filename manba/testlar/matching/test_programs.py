#!/usr/bin/env python3
"""4.2 darslaridagi 24 juft dastur uchun mustaqil oracle, CLI va benchmark."""
import base64, functools, importlib.util, itertools, json, os, platform, random, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from run import RUNNER
CAT={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
from cases import case as oldcase, benchmark as oldbench
IDS=['naive','naive-hamming','prefix','prefix-borders','kmp','kmp-count','kmp-automaton','automaton-dp','zfunc','z-search','periods','periods-root','rabin-karp','rk-rolling','hash','hash-mersenne','hash-lcp','hash-lexcompare','hash-2d','hash2d-double','shift-and','shift-and-wide','ntt-wildcard','fft-wildcard']
def word(r,n,alphabet='abc'):
    return ''.join(r.choices(alphabet,k=n))
def match(s,p,k=0):
    return [i for i in range(len(s)-len(p)+1) if sum(y!='?' and x!=y for x,y in zip(s[i:],p))<=k]
def case(id,r):
    s=word(r,r.randrange(25));p=word(r,r.randrange(1,10));n=len(s)
    if id=='naive-hamming':
        k=r.randrange(5);return [s,p,str(k)],' '.join(map(str,match(s,p,k)))
    if id=='prefix-borders':return [s],' '.join(str(k) for k in range(1,n) if s[:k]==s[-k:])
    if id=='kmp-count':return [s,p],str(len(match(s,p)))
    if id=='automaton-dp':
        p=word(r,r.randrange(1,6),'ab');n=r.randrange(10);return [p,str(n)],str(sum(p not in ''.join(x) for x in itertools.product('ab',repeat=n)))
    if id=='periods-root':
        s=s or 'a';n=len(s);k=next(k for k in range(1,n+1) if n%k==0 and s[:k]*(n//k)==s);return [s],f'{k} {s[:k]}'
    if id=='rk-rolling':return oldcase('rabin-karp',r)
    if id=='hash-mersenne':return oldcase('hash',r)
    if id=='hash-lexcompare':
        qs=[];out=[]
        for _ in range(12):
            l=r.randrange(n+1);rr=r.randrange(l,n+1);x=r.randrange(n+1);y=r.randrange(x,n+1);qs.append(f'{l} {rr} {x} {y}');u,v=s[l:rr],s[x:y];out.append(str((u>v)-(u<v)))
        return [s,str(len(qs)),*qs],'\n'.join(out)
    if id=='hash2d-double':return oldcase('hash-2d',r)
    if id=='shift-and-wide':
        m=r.choice([1,2,5,63,64,65,100,129]);p=word(r,m,'ab?');s=word(r,r.randrange(1,170),'ab');
        if r.random()<.5:s+=p.replace('?','a')
        return [s,p],' '.join(map(str,match(s,p)))
    if id=='fft-wildcard':return oldcase('ntt-wildcard',r)
    return oldcase(id,r)
def benchmark(id):
    r=random.Random(432);w=lambda n:word(r,n)
    if id=='naive-hamming':return ['a'*5000,'a'*999+'b','1'],'n=5000,m=1000'
    if id=='prefix-borders':return ['a'*200000],'n=200000'
    if id=='kmp-count':return ['a'*200000,'a'*1000],'n=200000,m=1000'
    if id=='automaton-dp':return [word(r,200,'ab'),'1000'],'n=1000,m=200'
    if id=='periods-root':return ['ab'*100000],'n=200000'
    if id=='rk-rolling':return ['a'*200000,'a'*999+'b'],'n=200000,m=1000'
    if id in ('hash-mersenne','hash-lexcompare'):
        n=q=100000;s=w(n);return [s,str(q),*[f'{i} {i+100} {i} {i+100}' for i in (r.randrange(n-100) for _ in range(q))]],'n=q=100000'
    if id=='hash2d-double':return ['400 400',*[w(400) for _ in range(400)],'30 30',*[w(30) for _ in range(30)]],'h=w=400,x=y=30'
    if id=='shift-and-wide':return [w(200000),word(r,256,'abc?')],'n=200000,m=256'
    if id=='fft-wildcard':return [w(20000),word(r,5000,'abc?')],'n=20000,m=5000'
    return oldbench(id,r),'Avvalgi katalog benchmark o‘lchami'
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
                    a,want=case(id,r);assert mod.solve(a)==want,(id,'Python',a,want,mod.solve(a));assert jrun(i,a)[0]==want,(id,'Java',a,want)
                raw=(p.parent/'input.txt').read_text();want=(p.parent/'output.txt').read_text().removesuffix('\n')
                for lang,cmd in [('Python',[sys.executable,str(p)]),('Java',['java','-cp',td,f'a{i}.Main'])]:
                    out=subprocess.run(cmd,input=raw,text=True,encoding='utf8',capture_output=True,check=True,timeout=20).stdout.removesuffix('\n');assert out==want,(id,lang,'sample',out,want)
                row={'id':id,'python_random':100,'java_random':100,'cli_samples':2};b=benchmark(id)
                if b:
                    a,desc=b;t=time.perf_counter();py=mod.solve(a);pms=(time.perf_counter()-t)*1000;j,jms=jrun(i,a);assert j==py,(id,'benchmark mismatch')
                    row.update(benchmark=desc,python_ms=round(pms,3),java_ms=round(jms,3),benchmark_equal=True)
                rows.append(row);print('PASS',id,row,flush=True)
        finally:proc.stdin.close();proc.wait(timeout=30)
    result={'python':platform.python_version(),'java':subprocess.run(['java','-version'],capture_output=True,text=True).stderr.splitlines()[0],'random_per_language':100,'method':'100 ta mustaqil oracle sinovi, CLI namuna. Yangi dasturlar uchun solve() vaqti: I/O va JVM start kirmaydi; katta testlarda tillararo javoblar solishtirildi.','results':rows}
    (Path(__file__).parent/'program-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
