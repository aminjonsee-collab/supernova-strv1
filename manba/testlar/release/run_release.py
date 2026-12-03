#!/usr/bin/env python3
"""Regressiyani vaqtinchalik nusxada bajaradi, eski hisobotlarni almashtirmaydi.
--core: 180 dastur, JS, build; --browser: DOM va HTTP sinovi (Playwright kerak).
--extra: RSS, anti-hash, katalog. HTTP bloklansa nonzero natija saqlanadi.
"""
import argparse,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).parent
ap=argparse.ArgumentParser();ap.add_argument('--core',action='store_true');ap.add_argument('--browser',action='store_true');ap.add_argument('--extra',action='store_true');args=ap.parse_args()
if not any(vars(args).values()):args.core=True;args.extra=True
OUT=HERE/'recheck';OUT.mkdir(exist_ok=True);rows=[]
with tempfile.TemporaryDirectory() as tmp:
    project=Path(tmp)/'site';shutil.copytree(ROOT,project,ignore=shutil.ignore_patterns('.git','__pycache__','recheck','.venv','venv','node_modules'))
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
    def run(name,cmd):
        print(name,flush=True)
        with (OUT/(name+'.log')).open('w',encoding='utf8') as f:
            rc=subprocess.run(cmd,cwd=project,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
        rows.append({'test':name,'returncode':rc});print('PASS' if rc==0 else 'FAIL',name,flush=True)
        (OUT/'status.json').write_text(json.dumps(rows,indent=2)+'\n')
    run('build',[sys.executable,'manba/build.py'])
    if args.core:
        run('base-programs',[sys.executable,'manba/testlar/run.py'])
        for d in ('lessons','matching','palindromes','automata','suffixes','combinatorics','dp','structures'):
            run(d+'-programs',[sys.executable,f'manba/testlar/{d}/test_programs.py'])
            run(d+'-js',['node',f'manba/testlar/{d}/test_content.js'])
        for d,f in [('visualizers','test'),('bank','test_bank'),('frontend','test_workspace'),('frontend','test_worker'),('release','test_catalog')]:run(d+'-'+f,['node',f'manba/testlar/{d}/{f}.js'])
    if args.extra:
        for f in ('test_memory','test_anti_hash','verify_static'):run(f,[sys.executable,f'manba/testlar/release/{f}.py'])
    if args.browser:
        for d,f in [('frontend','browser_dom'),('release','test_storage_dom'),('frontend','browser_http')]:run(f,[sys.executable,f'manba/testlar/{d}/{f}.py'])
    if args.core and (project/'manba/testlar/results.json').is_file():shutil.copy2(project/'manba/testlar/results.json',OUT/'base-results.json')
    for d in ('release','frontend','visualizers','bank','lessons','matching','palindromes','automata','suffixes','combinatorics','dp','structures'):
        for f in (project/'manba/testlar'/d).glob('*.json'):
            shutil.copy2(f,OUT/(d+'-'+f.name))
    for f in (project/'manba/testlar/frontend').glob('*.png'):shutil.copy2(f,OUT/f.name)
raise SystemExit(any(r['returncode'] for r in rows))
