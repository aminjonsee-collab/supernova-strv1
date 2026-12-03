#!/usr/bin/env python3
"""Linux: alohida CLI jarayoni uchun peak RSS (KiB), wall time, stdin/stdout bilan.
Avvalgi dars benchmarklari ishlatiladi; rasmiy judge limitlari emas.
"""
import importlib.util, json, os, random, shutil, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'testlar'))
from cases import benchmark as oldbench
CAT={x['id']:x for n in ('catalog.json','catalog-qoshimcha.json') for x in json.loads((ROOT/n).read_text())}
modules={}
for d in ('lessons','matching','palindromes','automata','suffixes','combinatorics','dp','structures'):
    spec=importlib.util.spec_from_file_location('bench_'+d, ROOT/'testlar'/d/'test_programs.py')
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    for ident in m.IDS:modules[ident]=m
assert set(modules)==set(CAT), (set(CAT)-set(modules),set(modules)-set(CAT))
if not Path('/usr/bin/time').exists():raise SystemExit('GNU time yo‘q')
rows=[]
with tempfile.TemporaryDirectory() as td:
    t=Path(td);paths=[]
    for i,(ident,p) in enumerate(CAT.items()):
        f=t/f'a{i}'/'Main.java';f.parent.mkdir();f.write_text(f'package a{i};\n'+(ROOT/p['java']).read_text());paths.append(str(f))
    subprocess.run(['javac','--release','21','-encoding','UTF-8','-d',td,*paths],check=True)
    for i,(ident,p) in enumerate(CAT.items()):
        b=modules[ident].benchmark(ident)
        a,desc=b if b else (oldbench(ident,random.Random(701+i)),'Asosiy katalog benchmark')
        inp='\n'.join(a)+'\n';row={'id':ident,'size':desc,'input_bytes':len(inp.encode())};outputs=[]
        for lang,cmd in [('python',[sys.executable,str(ROOT/p['python'])]),('java',['java','-Xmx768m','-cp',td,f'a{i}.Main'])]:
            f=t/'rss.txt';start=time.perf_counter()
            try:
                proc=subprocess.run(['/usr/bin/time','-f','%M','-o',str(f),*cmd],input=inp,text=True,encoding='utf8',capture_output=True,timeout=60)
                row[lang]={'wall_ms':round((time.perf_counter()-start)*1000,2),'peak_rss_kib':int(f.read_text().strip().splitlines()[-1]) if proc.returncode==0 else None,'returncode':proc.returncode}
                outputs.append(proc.stdout if proc.returncode==0 else None)
                if proc.returncode:row[lang]['error']=proc.stderr[:300]
            except (subprocess.TimeoutExpired,ValueError,OSError) as e:row[lang]={'error':str(e)};outputs.append(None)
        row['equal']=None not in outputs and outputs[0]==outputs[1];rows.append(row)
        (HERE/'memory-results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n'); print(ident,row['equal'],flush=True)
assert all(x['equal'] for x in rows)
