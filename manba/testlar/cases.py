"""Mustaqil sodda oracle va yuklama generatorlari. Seed runner tomonidan belgilanadi."""
import itertools, random, re
from collections import Counter
from functools import lru_cache

MATCH={'naive','kmp','kmp-automaton','rabin-karp','shift-and','z-search','ntt-wildcard'}
DISTINCT={'sam','suffix-app'}
PAL={'center','manacher'}
YES=lambda v:'YES' if v else 'NO'

def word(r,n,alphabet='abc'):
    return ''.join(r.choices(alphabet,k=n))
def words(r,n,k,alphabet='abc'):
    return [word(r,k,alphabet) for _ in range(n)]
def ints(v):return ' '.join(map(str,v))
def lines(v):return '\n'.join(map(str,v))
def lcp(s,t):
    i=0
    while i<min(len(s),len(t)) and s[i]==t[i]:i+=1
    return i
def intervals(r,n,q):
    return [tuple(sorted((r.randrange(n+1),r.randrange(n+1)))) for _ in range(q)]
def subseqs(s):return {''.join(s[i] for i in range(len(s)) if mask>>i&1) for mask in range(1<<len(s))}
def case(id,r):
    s=word(r,r.randrange(0,13));t=word(r,r.randrange(0,13));p=word(r,r.randrange(1,9));n=len(s)
    if id=='encoding':
        s=word(r,r.randrange(15),'abé中😀𝄞');return [s],ints(map(ord,s))
    if id=='strings':return [s],s[::-1]
    if id in ('fastio','lexsort'):
        v=[word(r,r.randrange(10)) for _ in range(r.randrange(1,12))]
        return [str(len(v))]+v,lines(map(len,v)) if id=='fastio' else lines(sorted(v))
    if id=='window':return [s],str(max((j-i for i in range(n+1) for j in range(i,n+1) if len(set(s[i:j]))==j-i),default=0))
    if id=='anagram':return [s,p],str(sum(sorted(s[i:i+len(p)])==sorted(p) for i in range(n-len(p)+1)))
    if id=='brackets':
        s=word(r,r.randrange(20),'()[]{}') if r.random()<.5 else r.choice(['','()[]{}','{[()]}','([)]','(()())','()()'])
        x=s
        while any(k in x for k in ('()','[]','{}')):
            for k in ('()','[]','{}'):x=x.replace(k,'')
        return [s],YES(not x)
    if id in MATCH:
        if id=='ntt-wildcard':p=word(r,r.randrange(1,9),'abc?')
        return [s,p],ints(i for i in range(n-len(p)+1) if all(x==y or y=='?' for x,y in zip(s[i:],p)))
    if id=='prefix':return [s],ints(max(k for k in range(i+1) if s[:k]==s[i+1-k:i+1]) for i in range(n))
    if id=='zfunc':return [s],ints(0 if i==0 else lcp(s,s[i:]) for i in range(n))
    if id=='periods':
        s=s or 'a';return [s],ints(i for i in range(1,len(s)+1) if s[i:]==s[:-i])
    if id in ('hash','pal-hash','mo','hash-lcp','kasai','segment-hash'):
        s=s or 'a';n=len(s);q=r.randrange(1,20);commands=[];out=[];v=list(s)
        for _ in range(q):
            l,h=intervals(r,n,1)[0]
            if id=='hash':
                x,y=intervals(r,n,1)[0];commands.append(ints([l,h,x,y]));out.append(YES(s[l:h]==s[x:y]))
            elif id in ('hash-lcp','kasai'):
                i,j=r.randrange(n),r.randrange(n);commands.append(ints([i,j]));out.append(lcp(s[i:],s[j:]))
            elif id=='pal-hash':commands.append(ints([l,h]));out.append(YES(s[l:h]==s[l:h][::-1]))
            elif id=='mo':commands.append(ints([l,h]));out.append(len(set(s[l:h])))
            elif r.random()<.4:
                i=r.randrange(n);c=r.choice('abc');commands.append(f'1 {i} {c}');v[i]=c
            else:commands.append(f'2 {l} {h}');out.append(YES(v[l:h]==v[l:h][::-1]))
        return [s,str(q)]+commands,lines(out)
    if id=='hash-2d':
        h,w,x,y=[r.randrange(1,8) for _ in range(4)];g=words(r,h,w);p=words(r,x,y)
        ans=sum(all(g[i+k][j:j+y]==p[k] for k in range(x)) for i in range(h-x+1) for j in range(w-y+1))
        return [f'{h} {w}']+g+[f'{x} {y}']+p,str(ans)
    if id in PAL or id=='eertree':
        v=[s[i:j] for i in range(n) for j in range(i+1,n+1) if s[i:j]==s[i:j][::-1]]
        return [s],str(len(set(v)) if id=='eertree' else len(v))
    if id=='pal-dp':return [s],str(max(len(x) for x in subseqs(s) if x==x[::-1]))
    if id=='trie':
        v=[word(r,r.randrange(0,8)) for _ in range(r.randrange(1,10))];q=[word(r,r.randrange(0,5)) for _ in range(r.randrange(1,10))]
        return [f'{len(v)} {len(q)}']+v+q,lines(sum(x.startswith(p) for x in v) for p in q)
    if id=='trie-game':
        v=[word(r,r.randrange(1,8)) for _ in range(r.randrange(1,10))]
        @lru_cache(None)
        def win(p):return any(not win(p+c) for c in 'abc' if any(x.startswith(p+c) for x in v))
        return [str(len(v))]+v,'WIN' if win('') else 'LOSE'
    if id=='aho-corasick':
        v=[word(r,r.randrange(1,7)) for _ in range(r.randrange(1,10))]
        return [s,str(len(v))]+v,lines(sum(s.startswith(p,i) for i in range(n)) for p in v)
    if id=='aho-dp':
        n=r.randrange(0,10);v=[word(r,r.randrange(1,5),'ab') for _ in range(r.randrange(1,5))]
        ans=sum(not any(p in x for p in v) for x in map(''.join,itertools.product('ab',repeat=n)))
        return [f'{n} {len(v)}']+v,str(ans)
    if id in DISTINCT:return [s],str(len({s[i:j] for i in range(n) for j in range(i+1,n+1)}))
    if id=='sam-lcs':return [s,t],str(max((j-i for i in range(n+1) for j in range(i,n+1) if s[i:j] in t),default=0))
    if id in ('suffix-array','suffix-radix'):return [s],ints(sorted(range(n),key=lambda i:s[i:]))
    if id=='suffix-tree':
        # Suffix trie ni to‘liq qurib, bir farzandli ichki tugunlarni siqamiz.
        tr={};x=s+'$'
        for i in range(len(x)):
            v=tr
            for c in x[i:]:v=v.setdefault(c,{})
        def count(v):return (len(v)!=1)+sum(count(u) for u in v.values())
        return [s],str(sum(count(v) for v in tr.values()))
    if id=='booth':return [s],min((s[i:]+s[:i] for i in range(n)),default='')
    if id=='duval':
        # CFL yagona: barcha bo‘linishlarni sinab, kamaymaydigan emas, kamayuvchi Lyndon faktorlarni topamiz.
        def ly(x):return all(x<x[i:]+x[:i] for i in range(1,len(x)))
        def rec(i,prev):
            if i==n:return []
            for j in range(i+1,n+1):
                x=s[i:j]
                if (prev is None or prev>=x) and ly(x):
                    rem=rec(j,x)
                    if rem is not None:return [x]+rem
            return None
        return [s],' '.join(rec(0,None))
    if id=='runs-basic':return [s],str(sum(s[i:i+k]==s[i+k:i+2*k] for i in range(n) for k in range(1,(n-i)//2+1)))
    if id=='lcs':
        # Maksimal uzunlikni to‘liq enumeratsiya bilan tekshiramiz. Optimal satrlar bir nechta bo‘lishi mumkin.
        common=subseqs(s)&subseqs(t);best=max(map(len,common));return [s,t],('LCS',best,common)
    if id=='edit-distance':
        @lru_cache(None)
        def ed(i,j):
            if i==n:return len(t)-j
            if j==len(t):return n-i
            return min(ed(i+1,j)+1,ed(i,j+1)+1,ed(i+1,j+1)+(s[i]!=t[j]))
        return [s,t],str(ed(0,0))
    if id=='distinct-subseq':return [s],str(len(subseqs(s))-1)
    if id in ('wildcard','regex-dp'):
        if id=='wildcard':p=word(r,r.randrange(12),'ab?*');regex=''.join('.*' if c=='*' else '.' if c=='?' else re.escape(c) for c in p)
        else:p=''.join(r.choice('ab.')+r.choice(['','*']) for _ in range(r.randrange(6)));regex=p
        return [s,p],YES(re.fullmatch(regex,s) is not None)
    if id=='subseq-automaton':
        v=[word(r,r.randrange(0,8)) for _ in range(r.randrange(1,10))];ss=subseqs(s)
        return [s,str(len(v))]+v,lines(YES(x in ss) for x in v)
    if id=='parsing':
        def expr(d):
            if d==0 or r.random()<.3:return str(r.randrange(10))
            return '('+expr(d-1)+r.choice('+-*')+expr(d-1)+')'
        x=expr(4);return [x],str(eval(x)%1000000007) # Faqat o‘zimiz generatsiya qilgan raqam/operatorlar.
    raise KeyError(id)

def matches(expect,actual):
    if isinstance(expect,tuple) and expect[0]=='LCS':
        k,_,s=actual.partition('\n');return k==str(expect[1]) and len(s)==expect[1] and s in expect[2]
    return actual==expect

def benchmark(id,r):
    w=lambda n:word(r,n,'abcdefghijklmnopqrstuvwxyz')
    if id=='encoding':return [word(r,100000,'abé中😀')]
    if id=='strings':return [w(200000)]
    if id=='fastio':return ['100000']+words(r,100000,20)
    if id=='lexsort':return ['50000']+words(r,50000,20)
    if id in ('window','prefix','zfunc','periods','booth','duval','distinct-subseq'):return ['a'*200000 if id in ('prefix','zfunc','periods','booth') else w(200000)]
    if id=='brackets':return ['('*100000+')'*100000]
    if id=='anagram':return [w(200000),w(1000)]
    if id=='naive':return ['a'*5000,'a'*999+'b']
    if id in ('kmp','z-search','rabin-karp','kmp-automaton','shift-and'):
        m=10000 if id=='kmp-automaton' else 63 if id=='shift-and' else 1000;n=100000 if id=='rabin-karp' else 200000
        return ['a'*n,'a'*(m-1)+'b']
    if id=='ntt-wildcard':return [w(20000),word(r,5000,'abc?')]
    if id=='hash-2d':return ['400 400']+words(r,400,400)+['20 20']+words(r,20,20)
    if id in ('hash','pal-hash','hash-lcp','kasai','segment-hash','mo'):
        n,q=(100000,50000) if id in ('hash','pal-hash') else (100000,10000) if id=='hash-lcp' else (50000,50000) if id=='kasai' else (50000,20000)
        s=w(n);v=[]
        for l,h in intervals(r,n,q):
            if id=='hash':v.append(ints([l,h,*intervals(r,n,1)[0]]))
            elif id in ('hash-lcp','kasai'):v.append(ints([r.randrange(n),r.randrange(n)]))
            elif id=='segment-hash':v.append(f'1 {r.randrange(n)} a' if r.random()<.5 else f'2 {l} {h}')
            else:v.append(ints([l,h]))
        return [s,str(q)]+v
    if id=='center':return ['a'*2000]
    if id=='manacher':return ['a'*200000]
    if id=='eertree':return ['a'*100000]
    if id=='pal-dp':return [w(2000)]
    if id=='trie':return ['30000 30000']+words(r,60000,10,'abcdefghijklmnopqrstuvwxyz')
    if id=='trie-game':return ['30000']+words(r,30000,10,'abcdefghijklmnopqrstuvwxyz')
    if id=='aho-corasick':return [w(100000),'10000']+words(r,10000,8,'abcdefghijklmnopqrstuvwxyz')
    if id=='aho-dp':return ['500 100']+words(r,100,10,'ab')
    if id in ('sam','suffix-array','suffix-radix','suffix-app','suffix-tree'):return [w(100000)]
    if id=='sam-lcs':return [w(100000),w(100000)]
    if id=='runs-basic':return ['a'*2000]
    if id in ('lcs','wildcard','regex-dp'):return [w(1500),word(r,1500,'ab?*') if id=='wildcard' else 'a*'*750 if id=='regex-dp' else w(1500)]
    if id=='edit-distance':return [w(2000),w(2000)]
    if id=='subseq-automaton':return [w(50000),'10000']+words(r,10000,20)
    if id=='parsing':return ['1+'*49999+'1']
    raise KeyError(id)

# Adversarial-uslubidagi maxsus namunalar. Kolliziya topishni kafolatlamaydi.
def special(id):
    if id in MATCH:
        vals=[('a'*90,'a'*31),('ab'*50,'abab'),('a'*100,'a'*60+'b'),('abc','abcdef'),('','a')]
        if id=='ntt-wildcard':vals += [('a'*100,'?'*64),('z'*100,'a'*63+'?')]
        return [([s,p],ints(i for i in range(len(s)-len(p)+1) if all(x==y or y=='?' for x,y in zip(s[i:],p)))) for s,p in vals]
    if id=='hash':
        s='a'*200+'b'+'a'*200;v=[(0,200,201,401),(0,201,200,401),(0,400,1,401),(0,0,401,401),(0,401,0,401)]
        return [([s,str(len(v))]+[ints(x) for x in v],lines(YES(s[l:h]==s[x:y]) for l,h,x,y in v))]
    if id=='pal-hash':
        s='a'*200+'b'+'a'*200;v=[(0,401),(0,400),(200,201),(0,0)]
        return [([s,str(len(v))]+[ints(x) for x in v],lines(YES(s[l:h]==s[l:h][::-1]) for l,h in v))]
    if id=='hash-lcp':
        s='a'*500+'b'+'a'*500;v=[(0,501),(0,1),(500,500),(500,501)]
        return [([s,str(len(v))]+[ints(x) for x in v],lines(lcp(s[i:],s[j:]) for i,j in v))]
    if id=='hash-2d':return [(['20 20']+['a'*20]*20+['5 5']+['a'*5]*5,'256')]
    if id=='segment-hash':return [(['a'*100,'5','2 0 100','1 0 b','2 0 100','1 99 b','2 0 100'],'YES\nNO\nYES')]
    return []
