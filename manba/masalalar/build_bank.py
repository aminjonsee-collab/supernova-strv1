#!/usr/bin/env python3
'''Tekshirilgan katalog yozuvlaridan takrorlanuvchi, oflayn masalalar bankini yig‘ish.''' 
import json,re
from pathlib import Path
from collections import Counter,defaultdict
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent
NAMES={'cf':'Codeforces','ac':'AtCoder','cses':'CSES','lc':'LeetCode'}
CATALOGS={'cf':['https://codeforces.com/problemset?tags=strings,implementation','https://codeforces.com/problemset?tags=string%20suffix%20structures','https://codeforces.com/problemset?order=BY_SOLVED_DESC&tags=data%20structures%2C2200-2600'], 'ac':['https://atcoder-tags.herokuapp.com/tag_search/String'], 'cses':['https://cses.fi/problemset/'], 'lc':['https://www.stealthinterview.ai/leetcode/tags/string','https://www.stealthinterview.ai/leetcode/tags/string-matching','https://www.stealthinterview.ai/leetcode/tags/trie','https://www.stealthinterview.ai/leetcode/tags/rolling-hash']}
EXTRA={'292','464','877','1025','1406','304','1074','1292'}
# Ushbu teglar yordamchi g‘oyani mashq qiladi, algoritmning o‘zi shart emas.
TRANSFER={'trie-game':{'lc-292','lc-464','lc-877','lc-1025','lc-1406'},'mo':{'cf-1660F1','cf-1660F2','cf-220B','cf-86D','cf-617E','cf-375D'},'hash-2d':{'lc-304','lc-1074','lc-1292','cf-1862A','cf-1850C','cf-1846B','cf-1796B'},'fft-wildcard':{'cf-1676C','cf-472G'}}
# Atamalar va murakkab algoritmlar boshqa usul bilan ham yechilishi mumkin.
ADVANCED={'hash-2d','fft-wildcard','eertree','manacher','trie-game','mo','suffix-tree','sam','sam-app','suffix-array','kasai','runs','duval','booth','aho-dp','aho-corasick','kmp-automaton','shift-and','segment-hash','hash-lcp','rabin-karp','pal-hash','hash','zfunc','prefix','kmp'}
def classify(src,value):
    if value in ('E','M','H'):return {'E':'easy','M':'medium','H':'hard'}[value]
    if value=='NA':return 'medium'
    v=int(value)
    if src=='cf':return 'easy' if v<=1200 else 'medium' if v<=1900 else 'hard'
    return 'easy' if v<800 else 'medium' if v<1600 else 'hard'
def links(src,ident,title):
    if src=='cf':
        m=re.fullmatch(r'(\d+)([A-Z]\d*)',ident);assert m,ident
        return f'https://codeforces.com/problemset/problem/{m[1]}/{m[2]}'
    if src=='ac':return f'https://atcoder.jp/contests/{ident.rsplit("_",1)[0]}/tasks/{ident}'
    if src=='cses':return f'https://cses.fi/problemset/task/{ident}/'
    slug=re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')
    return f'https://leetcode.com/problems/{slug}/'
def build():
    curriculum=json.loads((SOURCE/'curriculum.json').read_text());lesson_ids=[l['id'] for m in curriculum['modules'] for l in m['lessons']];known=set(lesson_ids);items=[];seen=set()
    for src in NAMES:
        for line in (ROOT/'manbalar'/f'{src}.tsv').read_text().splitlines():
            if not line.strip() or line.startswith('#'):continue
            ident,title,diff,tags,hint,analysis=line.split('|');pid=src+'-'+ident;assert pid not in seen and title and hint and analysis and '\n' not in hint,pid;seen.add(pid)
            tags=list(dict.fromkeys(tags.split(',')));assert set(tags)<=known,(pid,tags)
            url=links(src,ident,title);catalogs=CATALOGS[src]
            if src=='cses':catalogs=[url]
            elif src=='cf' and ident=='932G':catalogs=[url,'https://codeforces.com/blog/OtterZ']
            elif src=='ac' and ident=='abc054_b':catalogs=[url]
            elif src=='lc' and ident in {'292','464','877','1025','1406'}:catalogs=['https://walkccc.me/LeetCode/topics/special-topics/game-theory/']
            elif src=='lc' and ident in {'304','1292'}:catalogs=[f'https://leetcode.doocs.org/en/lc/{ident}/']
            elif src=='lc' and ident=='1074':catalogs=[url]
            elif src=='cf' and ident in {'220B','617E','375D','86D','455B','528D','827E','954I','472G','754E','744E','580E','316G2','316G3','932G','1984D'}:catalogs=[url]
            items.append(dict(id=pid,source=src,sourceName=NAMES[src],externalId=ident,title=title,url=url,difficulty=classify(src,diff),rating=int(diff) if re.fullmatch(r'-?\d+',diff) else None,difficultyOrigin=('official' if src=='cf' and diff.isdigit() or src=='lc' else 'estimated' if src=='ac' and diff!='NA' else 'local'),candidateLessons=tags,lessonIds=[],hint=hint,analysis=analysis,analysisType='preliminary' if 'Yo‘nalish:' in analysis or 'tasdiqlanmagan' in analysis else 'guide',verification='official-task' if src=='cses' or src=='ac' and ident=='abc054_b' else 'official-index' if src=='cf' else 'catalog-index',sources=catalogs))
    # Har bir yozuvga eng kam yuklangan mos darsni biriktirish. Augmenting path barcha imkoniyatni izlaydi.
    byid={p['id']:p for p in items};groups={l:[] for l in lesson_ids};candidates=defaultdict(list)
    for p in items:
        for l in p['candidateLessons']:candidates[l].append(p['id'])
    def assign(pid,visited):
        for l in sorted(byid[pid]['candidateLessons'],key=lambda l:(len(groups[l]),len(candidates[l]),l)):
            if l in visited:continue
            visited.add(l)
            if len(groups[l])<20:groups[l].append(pid);return True
            for old in list(groups[l]):
                if assign(old,visited):groups[l].remove(old);groups[l].append(pid);return True
        return False
    extra=[]
    for p in sorted(items,key=lambda p:(len(p['candidateLessons']),p['id'])):
        if not assign(p['id'],set()):extra.append(p['id'])
    # Darsga 10–20 ta topshiriq: kamida 10, imkon bo‘lsa 15; bir masala bir necha darsda bo‘lishi mumkin.
    for l in lesson_ids:
        for pid in sorted(candidates[l],key=lambda pid:(pid in TRANSFER.get(l,set()),byid[pid]['analysisType']=='preliminary',len(byid[pid]['candidateLessons']),pid)):
            if len(groups[l])>=15:break
            if pid not in groups[l]:groups[l].append(pid)
        assert 10<=len(groups[l])<=20,(l,len(groups[l]))
        for pid in groups[l]:byid[pid]['lessonIds'].append(l)
    for p in items:
        p['relatedPractice']=[l for l in p['lessonIds'] if p['id'] in TRANSFER.get(l,set()) or l in ADVANCED and l not in p['candidateLessons'][:1]]
        # Darajalar o‘quv maqsadida normallashtirilgan; aniq algoritm majburiy ekanini da’vo qilmaymiz.
        assert p['lessonIds'] or p['id'] in extra
    for src in NAMES:
        data=[p for p in items if p['source']==src];(ROOT/f'{src}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    return items,groups,extra
if __name__=='__main__':
    items,groups,extra=build();print('Noyob:',len(items),Counter(p['source'] for p in items));print('Darslar:',{k:len(v) for k,v in groups.items()});print('Faqat bank:',len(extra),extra)
