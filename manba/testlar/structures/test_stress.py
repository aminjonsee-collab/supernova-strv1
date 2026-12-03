"""Katta long qiymati va parser chuqurligining mustaqil CLI sinovi."""
from pathlib import Path
import subprocess, sys, tempfile, json
R=Path(__file__).resolve().parents[2]/'kodlar-qoshimcha'
checks=[]
for name,cases in [('mo-pairs',[('a'*100000+'\n1\n0 100000\n','4999950000')]),('parser-extended',[('('*100+'1'+')'*100+'\n','1'),('('*101+'1'+')'*101+'\n','ERROR'),('9'*10000+'\n',str((pow(10,10000,1000000007)-1)%1000000007))])]:
    d=R/name
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['javac','--release','21','-encoding','UTF-8','-d',td,str(d/'Main.java')],check=True)
        for i,(data,expected) in enumerate(cases):
            for lang,cmd in [('Python',[sys.executable,str(d/'main.py')]),('Java',['java','-cp',td,'Main'])]:
                actual=subprocess.run(cmd,input=data,text=True,encoding='utf8',capture_output=True,check=True,timeout=30).stdout.strip()
                assert actual==expected,(name,lang,i,actual,expected)
                checks.append({'program':name,'language':lang,'case':i,'expected':expected})
(Path(__file__).parent/'stress-results.json').write_text(json.dumps(checks,indent=2)+'\n');print('PASS:',len(checks))
