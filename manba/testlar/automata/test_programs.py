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
IDS=['trie','trie-exact','trie-game','trie-grundy','aho-corasick','aho-first','aho-dp','aho-matrix','sam','sam-occ','sam-lcs','sam-kth']
def case(id,r):
    if id in ('trie','trie-game','aho-corasick','aho-dp','sam','sam-lcs'):return oldcase(id,r)
    word=lambda n: ''.join(r.choices('abc',k=n))
    s=word(r.randrange(12));ps=[word(r.randrange(1,6)) for _ in range(r.randrange(1,8))]
    if id=='trie-exact':
        qs=ps[:]+[word(r.randrange(5)) for _ in range(3)]
        return [f'{len(ps)} {len(qs)}',*ps,*qs],'\n'.join(str(ps.count(x)) for x in qs)
    if id=='trie-grundy':
        pref=sorted({p[:i] for p in ps for i in range(len(p)+1)});qs=r.choices(pref,k=r.randrange(1,4))
        @functools.lru_cache(None)
        def win(state):
            return any(not win(tuple(sorted(state[:i]+(x+c,)+state[i+1:]))) for i,x in enumerate(state) for c in 'abc' if x+c in pref)
        return [f'{len(ps)} {len(qs)}',*ps,*qs],'WIN' if win(tuple(sorted(qs))) else 'LOSE'
    if id=='aho-first':return [s,str(len(ps)),*ps],'\n'.join(str(s.find(p)) for p in ps)
    if id=='aho-matrix':return oldcase('aho-dp',r)
    if id=='sam-occ':return [s,str(len(ps)),*ps],'\n'.join(str(sum(s.startswith(p,i) for i in range(len(s)))) for p in ps)
    if id=='sam-kth':
        a=sorted({s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1)});k=r.randrange(1,len(a)+3)
        return [s,str(k)],a[k-1] if k<=len(a) else 'NONE'
    raise ValueError(id)
def benchmark(id):
    r=random.Random(44);w=lambda n: ''.join(r.choices('abc',k=n))
    if id in ('trie','trie-exact'):
        a=[w(10) for _ in range(20000)];return ['20000 20000',*a,*a],'n=q=20000, |s|=10'
    if id=='trie-game':return ['20000',*[w(10) for _ in range(20000)]],'20000 so‘z, |s|=10'
    if id=='trie-grundy':
        a=[w(10) for _ in range(20000)];return ['20000 20000',*a,*[x[:5] for x in a]],'20000 so‘z va token'
    if id in ('aho-corasick','aho-first','sam-occ'):
        return [w(100000),'10000',*[w(8) for _ in range(10000)]],'n=100000, q=10000, |p|=8'
    if id=='aho-dp':return ['500 40',*[''.join(r.choices('ab',k=8)) for _ in range(40)]],'n=500, q=40, |p|=8'
    if id=='aho-matrix':return ['1000000000000000000 5','aaaaaa','abbaba','bbaabb','bbabab','aabbaa'],'n=10^18, q=5, |p|=6'
    if id=='sam':return [w(100000)],'n=100000'
    if id=='sam-kth':return [w(100000),'123456789'],'n=100000, k=123456789'
    if id=='sam-lcs':return [w(100000),w(100000)],'n=m=100000'
def special(id):
    # Har darsga xos chegaraviy va adversarial holatlar; etalon formulalar mustaqil.
    def fib(n):
        if n==0:return (0,1)
        a,b=fib(n//2);m=1000000007;c=a*(2*b-a)%m;d=(a*a+b*b)%m
        return (d,(c+d)%m) if n%2 else (c,d)
    huge=10**18
    cases={
      'trie': [(['3 3','a','ab','ab','a','ab','b'],'3\n2\n0')],
      'trie-exact': [(['3 4','a','ab','ab','a','ab','b',''],'1\n2\n0\n0')],
      'trie-game': [(['2','a','ab'],'LOSE'),(['1','a'],'WIN')],
      'trie-grundy': [(['2 2','a','ab','a','a'],'LOSE'),(['1 1','a',''],'WIN')],
      'aho-corasick': [(['aaaaa','4','a','aa','aaa','aa'],'5\n4\n3\n4')],
      'aho-first': [(['ushers','4','he','she','hers','his'],'2\n1\n2\n-1'),(['','1','a'],'-1')],
      'aho-dp': [(['5 2','aba','b'],'1'),(['0 2','a','b'],'1'),(['8 0'],'256')],
      'aho-matrix': [([f'{huge} 1','aa'],str(fib(huge+2)[0])),([f'{huge} 0'],str(pow(2,huge,1000000007))),(['5 2','aba','b'],'1'),(['0 2','a','b'],'1')],
      'sam': [(['abb'],'5'),(['a'*1000],'1000'),([''],'0')],
      'sam-occ': [(['abb','4','b','ab','bb','z'],'2\n1\n1\n0'),(['a'*1000,'2','a','aaa'],'1000\n998')],
      'sam-lcs': [(['ababa','cbabac'],'4'),(['','abc'],'0')],
      'sam-kth': [(['aba','5'],'ba'),(['aba','6'],'NONE'),(['a'*1000,'1000'],'a'*1000),(['','1'],'NONE')],
    }
    return cases[id]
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
