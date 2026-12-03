#!/usr/bin/env python3
"""4.8 darslaridagi 6 juft dastur uchun mustaqil oracle, CLI va benchmark."""
import base64, functools, importlib.util, itertools, json, os, platform, random, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from run import RUNNER
CAT={x['id']:x for name in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/name).read_text())}
from cases import case as oldcase, benchmark as oldbench
IDS=['segment-hash','segment-double-hash','mo','mo-pairs','parsing','parser-extended']
import ast,re
M=1000000007
def ev(t):
    if isinstance(t,ast.Constant) and type(t.value)==int:return t.value%M
    if isinstance(t,ast.UnaryOp) and isinstance(t.op,(ast.UAdd,ast.USub)):return ev(t.operand)*(-1 if isinstance(t.op,ast.USub) else 1)%M
    if isinstance(t,ast.BinOp) and isinstance(t.op,(ast.Add,ast.Sub,ast.Mult)):
        x,y=ev(t.left),ev(t.right);return (x+y if isinstance(t.op,ast.Add) else x-y if isinstance(t.op,ast.Sub) else x*y)%M
    raise ValueError()
def valid(id,a,out):
    s=a[0];v=[]
    if id.startswith('segment'):
        s=list(s)
        for line in a[2:]:
            op,l,r=line.split();l=int(l)
            if op=='1':s[l]=r
            else:
                t=s[l:int(r)];v.append('YES' if t==t[::-1] else 'NO')
    elif id.startswith('mo'):
        for line in a[2:]:
            l,r=map(int,line.split());t=s[l:r];v.append(str(len(set(t)) if id=='mo' else sum(t[i]==t[j] for i in range(len(t)) for j in range(i+1,len(t)))))
    else:
        try:
            if not re.fullmatch(r'[0-9+*() \t-]+',s):raise ValueError()
            return out==str(ev(ast.parse(s.strip(),mode='eval').body))
        except (ValueError,SyntaxError):return out=='ERROR'
    return out=='\n'.join(v)
def expression(r,d,ext):
    if not d or r.randrange(4)==0:return ('-+' if ext and r.randrange(3)==0 else '')+str(r.randrange(10000 if ext else 10))
    return '('+expression(r,d-1,ext)+r.choice('+-*')+expression(r,d-1,ext)+')'
def case(id,r):
    if id.startswith(('segment','mo')):
        n=r.randrange(22);s=''.join(r.choices('abc',k=n));ops=[]
        for _ in range(r.randrange(1,25)):
            l=r.randrange(n+1);u=r.randrange(l,n+1)
            if id.startswith('segment'):ops.append(f'1 {r.randrange(n)} {r.choice("abc")}' if n and r.randrange(3)==0 else f'2 {l} {u}')
            else:ops.append(f'{l} {u}')
        return [s,str(len(ops)),*ops]
    return [expression(r,4,id=='parser-extended')]
def special(id):
    if id.startswith('segment'):return [['','1','2 0 0'],['abc','4','2 0 3','1 2 a','2 0 3','2 1 2'],['abcdefgh','1','2 1 7'],['aaaaa','3','1 0 b','2 0 5','2 1 5']]
    if id.startswith('mo'):return [['','1','0 0'],['aaaaa','3','0 5','2 2','4 5'],['abcde','4','4 5','0 1','3 3','0 5']]
    if id=='parsing':return [[x] for x in ['8-3-2','8-(3-2)','2+3*4','(2+3)*4','0-9','9*9*9']]
    return [[x] for x in ['8-3-2','8-(3-2)','2+3*4','12 - -3 * (2+4)','--5','2*-3','1 2','()', '2+','(3','4**5','9)','', '12345678901234567890','0-9','  2 + 4  ']]
def benchmark(id):
    r=random.Random(48)
    if id.startswith(('segment','mo')):
        n=50000;q=10000 if id.startswith('segment') else 4000;s=''.join(r.choices('abcde',k=n));ops=[]
        for k in range(q):
            l=r.randrange(n);u=r.randrange(l,n+1)
            ops.append((f'1 {l} a' if k%3==0 else f'2 {l} {u}') if id.startswith('segment') else f'{l} {u}')
        return [s,str(q),*ops],f'n={n}, q={q}'
    return ['+'.join(['1']*50000)],'50000 operand'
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
