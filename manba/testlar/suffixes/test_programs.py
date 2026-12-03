#!/usr/bin/env python3
"""4.4 darslaridagi 12 juft dastur uchun mustaqil oracle, CLI va benchmark."""
import base64, functools, importlib.util, itertools, json, os, platform, random, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from run import RUNNER
CAT={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
from cases import case as oldcase, benchmark as oldbench
IDS=['suffix-array','suffix-radix','kasai','kasai-array','suffix-app','suffix-kth','suffix-tree','ukkonen']
def lcp(a,b):
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]:i+=1
    return i
def case(id,r):
    if id in ('suffix-array','suffix-radix','kasai','suffix-app','suffix-tree'):return oldcase(id,r)
    s=''.join(r.choices('abc',k=r.randrange(17)))
    if id=='kasai-array':
        a=sorted(s[i:] for i in range(len(s)));return [s],' '.join(str(lcp(x,y)) for x,y in zip(a,a[1:]))
    if id=='suffix-kth':
        a=sorted({s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1)});k=r.randrange(1,len(a)+3);return [s,str(k)],a[k-1] if k<=len(a) else 'NONE'
    if id=='ukkonen':
        t={};x=s+'$'
        for i in range(len(x)):
            v=t
            for c in x[i:]:v=v.setdefault(c,{})
        def count(v):return (len(v)!=1)+sum(count(u) for u in v.values())
        return [s],str(sum(count(v) for v in t.values()))
def benchmark(id):
    r=random.Random(45);s=''.join(r.choices('abcd',k=100000))
    if id=='kasai':return oldbench(id,r),'n=q=50000'
    if id=='suffix-kth':return [s,'123456789'],'n=100000'
    return [s],'n=100000'
def special(id):
    if id in ('suffix-array','suffix-radix'):return [([''],' ' .strip()),(['aaaa'],'3 2 1 0'),(['banana'],'5 3 1 0 4 2')]
    if id=='kasai':return [(['a','1','0 0'],'1'),(['banana','3','1 3','0 4','2 2'],'3\n0\n4')]
    if id=='kasai-array':return [([''],''),(['a'],''),(['aaaa'],'1 2 3')]
    if id=='suffix-app':return [([''],'0'),(['aaaa'],'4'),(['banana'],'15')]
    if id=='suffix-kth':return [(['','1'],'NONE'),(['aaaa','4'],'aaaa'),(['aaaa','5'],'NONE')]
    return [([''],'1'),(['a'],'2'),(['aaaa'],'8'),(['banana'],'10')]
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
                for a,want in special(id):
                    assert mod.solve(a)==want,(id,'Python special',a,want);assert jrun(i,a)[0]==want,(id,'Java special',a,want)
                raw=(p.parent/'input.txt').read_text();want=(p.parent/'output.txt').read_text().removesuffix('\n')
                for lang,cmd in [('Python',[sys.executable,str(p)]),('Java',['java','-cp',td,f'a{i}.Main'])]:
                    out=subprocess.run(cmd,input=raw,text=True,encoding='utf8',capture_output=True,check=True,timeout=20).stdout.removesuffix('\n');assert out==want,(id,lang,'sample',out,want)
                row={'id':id,'python_random':100,'java_random':100,'cli_samples':2,'special_per_language':len(special(id))};b=benchmark(id)
                if b:
                    a,desc=b;t=time.perf_counter();py=mod.solve(a);pms=(time.perf_counter()-t)*1000;j,jms=jrun(i,a);assert j==py,(id,'benchmark mismatch')
                    row.update(benchmark=desc,python_ms=round(pms,3),java_ms=round(jms,3),benchmark_equal=True)
                rows.append(row);print('PASS',id,row,flush=True)
        finally:proc.stdin.close();proc.wait(timeout=30)
    result={'python':platform.python_version(),'java':subprocess.run(['java','-version'],capture_output=True,text=True).stderr.splitlines()[0],'random_per_language':100,'method':'100 ta mustaqil oracle sinovi, maxsus testlar va CLI namuna. Yangi dasturlar uchun solve() vaqti: I/O va JVM start kirmaydi; katta testlarda tillararo javoblar solishtirildi.','results':rows}
    (Path(__file__).parent/'program-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
