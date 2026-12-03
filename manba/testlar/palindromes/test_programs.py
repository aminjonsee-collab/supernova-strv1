#!/usr/bin/env python3
"""4.3 darslaridagi 10 juft dastur uchun mustaqil oracle, CLI va benchmark."""
import base64, functools, importlib.util, itertools, json, os, platform, random, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from run import RUNNER
CAT={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
from cases import case as oldcase, benchmark as oldbench
IDS=['center','center-longest','manacher','manacher-queries','eertree','eertree-frequency','pal-dp','pal-dp-partition','pal-hash','pal-hash-longest']
def case(id,r):
    n=r.randrange(0,13);s=''.join(r.choices('abc',k=n));pals=[s[l:h] for l in range(n) for h in range(l+1,n+1) if s[l:h]==s[l:h][::-1]]
    if id in ('center','manacher'):return [s],str(len(pals))
    if id=='eertree':return [s],str(len(set(pals)))
    if id=='eertree-frequency':return [s],str(max((len(p)*pals.count(p) for p in set(pals)),default=0))
    if id in ('center-longest','pal-hash-longest'):return [s],max(pals,key=len,default='')
    if id in ('manacher-queries','pal-hash'):
        qs=[];out=[]
        for _ in range(15):
            l=r.randrange(n+1);h=r.randrange(l,n+1);qs.append(f'{l} {h}');out.append('YES' if s[l:h]==s[l:h][::-1] else 'NO')
        return [s,str(len(qs)),*qs],'\n'.join(out)
    if id=='pal-dp':
        best=0
        for mask in range(1<<n):
            t=''.join(s[i] for i in range(n) if mask>>i&1)
            if t==t[::-1]:best=max(best,len(t))
        return [s],str(best)
    if id=='pal-dp-partition':
        @functools.lru_cache(None)
        def f(i):return 0 if i==n else min(1+f(j) for j in range(i+1,n+1) if s[i:j]==s[i:j][::-1])
        return [s],str(f(0))
    raise ValueError(id)
def benchmark(id):
    r=random.Random(43)
    if id in ('center','center-longest','pal-dp-partition'):return ['a'*2000],'n=2000, bir xil harflar'
    if id=='pal-dp':return [''.join(r.choices('abc',k=2000))],'n=2000'
    if id in ('manacher','eertree','eertree-frequency'):return ['a'*200000],'n=200000, bir xil harflar'
    if id=='pal-hash-longest':return ['a'*20000],'n=20000, bir xil harflar'
    if id in ('pal-hash','manacher-queries'):
        n=q=100000;s=''.join(r.choices('abc',k=n));qs=[]
        for _ in range(q):
            l=r.randrange(n+1);h=r.randrange(l,n+1);qs.append(f'{l} {h}')
        return [s,str(q),*qs],'n=q=100000'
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
