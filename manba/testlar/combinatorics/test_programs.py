#!/usr/bin/env python3
"""4.6 darslaridagi 6 juft dastur uchun mustaqil oracle, CLI va benchmark."""
import base64, functools, importlib.util, itertools, json, os, platform, random, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from run import RUNNER
CAT={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
from cases import case as oldcase, benchmark as oldbench
IDS=['booth','booth-classic','duval','duval-rotation','runs-basic','main-lorentz']
def oracle(id,s):
    if id in ('booth','booth-classic','duval-rotation'):
        return min((s[i:]+s[:i] for i in range(len(s))),default='')
    if id=='duval':
        @functools.lru_cache(None)
        def rec(i,prev):
            if i==len(s):return ()
            for j in range(i+1,len(s)+1):
                w=s[i:j]
                if (prev is None or prev>=w) and all(w<w[k:] for k in range(1,len(w))):
                    tail=rec(j,w)
                    if tail is not None:return (w,)+tail
            return None
        return ' '.join(rec(0,None))
    return str(sum(s[i:i+k]==s[i+k:i+2*k] for i in range(len(s)) for k in range(1,(len(s)-i)//2+1)))
def case(id,r):
    s=''.join(r.choices('abc',k=r.randrange(17)));return [s],oracle(id,s)
def special(id):
    return [([s],oracle(id,s)) for s in ('','a','aaaa','alfa','aaba','aaaba','ababab','baca','abcabcabc','zzzy','abacaba','abaaba')]
def benchmark(id):
    if id=='runs-basic':return ['a'*2000],'n=2000 (bir xil)'
    if id=='main-lorentz':return ['a'*100000],'n=100000 (bir xil)'
    return [''.join(random.Random(46).choices('abcd',k=200000))],'n=200000'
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
                exhaustive=0
                if id in ('booth-classic','duval-rotation','main-lorentz'):
                    for length in range(10):
                        for chars in itertools.product('ab',repeat=length):
                            a=[''.join(chars)];want=oracle(id,a[0]);assert mod.solve(a)==want,(id,a,want);assert jrun(i,a)[0]==want,(id,a,want);exhaustive+=1
                for a,want in special(id):
                    assert mod.solve(a)==want,(id,'Python special',a,want);assert jrun(i,a)[0]==want,(id,'Java special',a,want)
                raw=(p.parent/'input.txt').read_text();want=(p.parent/'output.txt').read_text().removesuffix('\n')
                for lang,cmd in [('Python',[sys.executable,str(p)]),('Java',['java','-cp',td,f'a{i}.Main'])]:
                    out=subprocess.run(cmd,input=raw,text=True,encoding='utf8',capture_output=True,check=True,timeout=20).stdout.removesuffix('\n');assert out==want,(id,lang,'sample',out,want)
                row={'id':id,'python_random':100,'java_random':100,'cli_samples':2,'special_per_language':len(special(id)),'exhaustive_per_language':exhaustive};b=benchmark(id)
                if b:
                    a,desc=b;t=time.perf_counter();py=mod.solve(a);pms=(time.perf_counter()-t)*1000;j,jms=jrun(i,a);assert j==py,(id,'benchmark mismatch')
                    
                    if id in ('runs-basic','main-lorentz'):assert py==str(len(a[0])**2//4)
                    row.update(benchmark=desc,python_ms=round(pms,3),java_ms=round(jms,3),benchmark_equal=True)
                rows.append(row);print('PASS',id,row,flush=True)
        finally:proc.stdin.close();proc.wait(timeout=30)
    result={'python':platform.python_version(),'java':subprocess.run(['java','-version'],capture_output=True,text=True).stderr.splitlines()[0],'random_per_language':100,'method':'100 ta mustaqil oracle sinovi, maxsus testlar va CLI namuna. Yangi dasturlar uchun solve() vaqti: I/O va JVM start kirmaydi; katta testlarda tillararo javoblar solishtirildi.','results':rows}
    (Path(__file__).parent/'program-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
