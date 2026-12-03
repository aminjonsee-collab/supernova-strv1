#!/usr/bin/env python3
"""JDK 21 + Python: mustaqil oracle, CLI, benchmark."""
import argparse, base64, importlib.util, json, os, platform, random, subprocess, tempfile, time
from pathlib import Path
from cases import case, matches, benchmark, special
ROOT=Path(__file__).resolve().parents[1]
CAT=json.loads((ROOT/'catalog.json').read_text())
RUNNER='''import java.io.*;import java.util.*;import java.nio.charset.StandardCharsets;import java.lang.reflect.*;
public class Runner { public static void main(String[] args)throws Exception{BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));String id;while((id=br.readLine())!=null){int n=Integer.parseInt(br.readLine());String[] a=new String[n];for(int i=0;i<n;i++)a[i]=new String(Base64.getDecoder().decode(br.readLine()),StandardCharsets.UTF_8);Method m=Class.forName(id+".Main").getDeclaredMethod("solve",String[].class);m.setAccessible(true);long t=System.nanoTime();String s=(String)m.invoke(null,(Object)a);long dt=System.nanoTime()-t;System.out.println(dt+" "+Base64.getEncoder().encodeToString(s.getBytes(StandardCharsets.UTF_8)));System.out.flush();}}}'''
def enc(s):return base64.b64encode(s.encode()).decode()
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--resume',action='store_true');ap.add_argument('--count',type=int,default=100);ap.add_argument('--seed',type=int,default=20261203);ap.add_argument('--no-benchmark',action='store_true');ap.add_argument('--output',type=Path,default=ROOT/'testlar'/'results.json');args=ap.parse_args()
    if args.count<1:ap.error('count >= 1')
    results=[]
    if args.resume and args.output.exists():
        old=json.loads(args.output.read_text())
        if old['seed']!=args.seed or old['count_per_language']!=args.count:ap.error('Resume seed/count mos emas')
        results=old['results']
    completed={x['id'] for x in results}
    report=dict(seed=args.seed,count_per_language=args.count,python=platform.python_version(),java=subprocess.run(['java','-version'],capture_output=True,text=True).stderr.splitlines()[0],platform=platform.platform(),cpu=os.cpu_count(),method='Bir marta solve() o‘lchovi: I/O, JVM start va test generatsiyasi kiritilmagan; Java kichik testlardan keyin. Katta input natijalari tillararo solishtirilgan, mustaqil oracle bilan to‘liq tekshirilmagan.',results=results)
    def save():args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2))
    with tempfile.TemporaryDirectory() as temp:
        tmp=Path(temp);files=[]
        for i,s in enumerate(CAT):
            path=tmp/f'a{i}'/'Main.java';path.parent.mkdir();path.write_text(f'package a{i};\n'+(ROOT/'kodlar'/s['id']/'Main.java').read_text());files.append(str(path))
        (tmp/'Runner.java').write_text(RUNNER);subprocess.run(['javac','-encoding','UTF-8','--release','21','-d',temp,*files,str(tmp/'Runner.java')],check=True)
        proc=subprocess.Popen(['java','-Xmx768m','-cp',temp,'Runner'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,encoding='utf8',bufsize=1)
        def java(i,a):
            proc.stdin.write(f'a{i}\n{len(a)}\n'+''.join(enc(x)+'\n' for x in a));proc.stdin.flush();line=proc.stdout.readline().rstrip('\n');dt,_,out=line.partition(' ')
            if not dt:raise RuntimeError('Java runner closed')
            return base64.b64decode(out).decode(),int(dt)/1e6
        try:
            for i,s in enumerate(CAT):
                id=s['id']
                if id in completed:continue
                r=random.Random(args.seed+i);p=ROOT/'kodlar'/id/'main.py';sp=importlib.util.spec_from_file_location(f'mod{i}',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
                row=dict(id=id,random_python=0,random_java=0,special_python=0,special_java=0,cli_python=False,cli_java=False,benchmark_python_ms=None,benchmark_java_ms=None,benchmark_equal=None,errors=[])
                data=[case(id,r) for _ in range(args.count)];extra=special(id)
                for kind,items in [('random',data),('special',extra)]:
                    for a,e in items:
                        for lang,fn in [('python',lambda:m.solve(a)),('java',lambda:java(i,a)[0])]:
                            try:
                                out=fn()
                                if matches(e,out):row[kind+'_'+lang]+=1
                                elif len(row['errors'])<5:row['errors'].append(f'{kind} {lang}: {a!r}: {out!r} != {e!r}')
                            except Exception as ex:
                                if len(row['errors'])<5:row['errors'].append(f'{kind} {lang}: {a!r}: {ex!r}')
                a,e=data[0];raw='\n'.join(a)+'\n'
                for lang,cmd in [('python',[os.sys.executable,str(p)]),('java',['java','-cp',temp,f'a{i}.Main'])]:
                    try:
                        out=subprocess.run(cmd,input=raw,text=True,encoding='utf8',capture_output=True,check=True,timeout=15).stdout
                        row['cli_'+lang]=matches(e,out.removesuffix('\n'))
                        if not row['cli_'+lang]:row['errors'].append(f'CLI {lang}: {out!r}')
                    except Exception as ex:row['errors'].append(f'CLI {lang}: {ex!r}')
                if not args.no_benchmark and not row['errors']:
                    a=benchmark(id,random.Random(args.seed+10000+i));t=time.perf_counter();py=m.solve(a);row['benchmark_python_ms']=round((time.perf_counter()-t)*1000,3);j,jms=java(i,a);row['benchmark_java_ms']=round(jms,3)
                    row['benchmark_equal']=py==j
                    if py!=j:row['errors'].append('Benchmark: Java va Python javoblari farq qiladi')
                results.append(row);print(f'{id:20} {row["random_python"]:3}/{row["random_java"]:3} special={row["special_python"]}/{row["special_java"]} ms={row["benchmark_python_ms"]}/{row["benchmark_java_ms"]} errors={len(row["errors"])}',flush=True);save()
        finally:
            proc.stdin.close();proc.wait(timeout=30)
    save()
    if any(x['errors'] or x['random_python']!=args.count or x['random_java']!=args.count or not x['cli_python'] or not x['cli_java'] for x in results):raise SystemExit(1)
if __name__=='__main__':main()
