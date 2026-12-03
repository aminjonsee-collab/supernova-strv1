#!/usr/bin/env python3
"""4.1 darslaridagi 14 juft dastur uchun mustaqil oracle, CLI va benchmark."""
import base64, functools, importlib.util, itertools, json, os, platform, random, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from run import RUNNER
CAT={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
LESSONS=json.loads((ROOT/'curriculum.json').read_text())['modules'][0]['lessons']
IDS=[id for l in LESSONS for id in l['programs']]
M=10**9+7

def word(r,n=None,alphabet='abcxyz'):
    return ''.join(r.choices(alphabet,k=r.randint(0,12) if n is None else n))

def compare(a,b):
    for x,y in zip(a,b):
        if x!=y:return -1 if ord(x)<ord(y) else 1
    return (len(a)>len(b))-(len(a)<len(b))

def lcp(a,b):
    return max((k for k in range(min(len(a),len(b))+1) if a[:k]==b[:k]),default=0)

@functools.lru_cache(None)
def catalan_brute(n):
    ans=0
    for chars in itertools.product('()',repeat=2*n):
        bal=0
        for c in chars:
            bal+=1 if c=='(' else -1
            if bal<0:break
        else:ans+=bal==0
    return ans

def case(id,r):
    s=word(r)
    if id=='encoding':
        s=word(r,alphabet='aZ 7é😀中');return [s],' '.join(str(int.from_bytes(c.encode('utf-32-be'),'big')) for c in s)
    if id=='encoding-count':return [s],' '.join(str(s.count(c)) for c in 'abcdefghijklmnopqrstuvwxyz')
    if id=='strings':return [s],s[::-1]
    if id=='strings-reverse-range':
        l=r.randrange(len(s)+1);rr=r.randrange(l,len(s)+1);return [s,f'{l} {rr}'],s[:l]+s[l:rr][::-1]+s[rr:]
    if id=='fastio':
        a=[word(r,alphabet='ab c') for _ in range(r.randint(1,8))];return [str(len(a)),*a],'\n'.join(str(len(x)) for x in a)
    if id=='fastio-sum':
        a=[r.randint(-10**12,10**12) for _ in range(r.randint(0,20))];return [str(len(a)),*['  '.join(map(str,a[i:i+3])) for i in range(0,len(a),3)]],str(sum(a))
    if id in ('lexsort','lexsort-max-lcp'):
        a=[word(r) for _ in range(r.randint(1,10))]
        if id=='lexsort':out='\n'.join(sorted(a,key=functools.cmp_to_key(compare)))
        else:out=str(max((lcp(x,y) for i,x in enumerate(a) for y in a[i+1:]),default=0))
        return [str(len(a)),*a],out
    if id=='window':return [s],str(max((j-i for i in range(len(s)+1) for j in range(i,len(s)+1) if len(set(s[i:j]))==j-i),default=0))
    if id=='window-at-most':
        k=r.randrange(0,8);return [s,str(k)],str(sum(len(set(s[i:j]))<=k for i in range(len(s)) for j in range(i+1,len(s)+1)))
    if id=='anagram':
        p=word(r,r.randint(1,8));return [s,p],str(sum(sorted(s[i:i+len(p)])==sorted(p) for i in range(len(s)-len(p)+1)))
    if id=='anagram-prefix-count':
        qs=[];out=[]
        for _ in range(r.randint(1,10)):
            l=r.randrange(len(s)+1);rr=r.randrange(l,len(s)+1);c=r.choice('abcxyz');qs.append(f'{l} {rr} {c}');out.append(str(s[l:rr].count(c)))
        return [s,str(len(qs)),*qs],'\n'.join(out)
    if id=='brackets':
        if r.random()<.4:s='()' * r.randrange(7)
        else:s=word(r,alphabet='()[]{}')
        t=s
        while True:
            u=t.replace('()','').replace('[]','').replace('{}','')
            if u==t:break
            t=u
        return [s],'YES' if not t else 'NO'
    if id=='brackets-catalan':
        n=r.randrange(8);return [str(n)],str(catalan_brute(n))
    raise ValueError(id)

def benchmark(id):
    r=random.Random(619)
    if id=='encoding-count':return [word(r,200000)],'n=200000'
    if id=='strings-reverse-range':return [word(r,200000),'0 200000'],'n=200000, to‘liq interval'
    if id=='fastio-sum':return ['200000', ' '.join(['1000000000']*200000)],'n=200000'
    if id=='lexsort-max-lcp':return ['50000',*[word(r,20) for _ in range(50000)]],'q=50000, L=20'
    if id=='window-at-most':return ['a'*200000,'1'],'n=200000 (long chegarasi)'
    if id=='anagram-prefix-count':return [word(r,100000),'100000',*['0 100000 a']*100000],'n=q=100000'
    if id=='brackets-catalan':return ['2000'],'n=2000'
    return None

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
                    if id=='window-at-most':assert py==str(200000*200001//2)
                    if id=='brackets-catalan':
                        import math
                        assert py==str((math.comb(4000,2000)//2001)%M)
                    row.update(benchmark=desc,python_ms=round(pms,3),java_ms=round(jms,3),benchmark_equal=True)
                rows.append(row);print('PASS',id,row,flush=True)
        finally:proc.stdin.close();proc.wait(timeout=30)
    result={'python':platform.python_version(),'java':subprocess.run(['java','-version'],capture_output=True,text=True).stderr.splitlines()[0],'random_per_language':100,'method':'100 ta mustaqil oracle sinovi, CLI namuna. Yangi dasturlar uchun solve() vaqti: I/O va JVM start kirmaydi; katta testlarda tillararo javoblar solishtirildi.','results':rows}
    (Path(__file__).parent/'program-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
